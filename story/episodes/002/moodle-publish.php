<?php
// On either Moodle host: php story/episodes/002/moodle-publish.php [--verify]
// Then run the website's build-three-styles.php --overview-only for the forward link.
if (PHP_SAPI !== 'cli') {
    exit;
}
define('CLI_SCRIPT', true);
require '/var/www/moodle/config.php';
require_once $CFG->dirroot . '/course/modlib.php';
require_once $CFG->dirroot . '/course/lib.php';
\core\session\manager::set_user(get_admin());
$course = get_course(SITEID);
$overview = $DB->get_field('page', 'id', ['course' => SITEID, 'name' => 'Silver Tongue - The Overview Comic'], MUST_EXIST);
$previous = get_coursemodule_from_instance('page', $overview, SITEID, false, MUST_EXIST);
$url = new moodle_url('/mod/page/view.php', ['id' => $previous->id]);
$html = str_replace('OVERVIEW_URL', $url->out(false), file_get_contents(__DIR__ . '/moodle.html'));
$image = __DIR__ . '/panel-01.png';
if (!str_contains($html, '@@PLUGINFILE@@/panel-01.png') || !is_readable($image)) {
    throw new RuntimeException('Missing page content or original image');
}
$key = ['course' => SITEID, 'idnumber' => 'silver-tongue-002'];
$name = 'Silver Tongue - Episode 002: Take One';
$verify = ($argv[1] ?? '') === '--verify';
$transaction = $DB->start_delegated_transaction();
if (!$DB->record_exists('course_modules', $key)) {
    if ($verify || $DB->record_exists('page', ['course' => SITEID, 'name' => $name])) {
        throw new RuntimeException('No matching module ID. Check for an existing page before creating.');
    }
    $data = add_moduleinfo((object)[
        'course' => SITEID, 'section' => 1, 'modulename' => 'page',
        'module' => $DB->get_field('modules', 'id', ['name' => 'page'], MUST_EXIST),
        'cmidnumber' => $key['idnumber'], 'name' => $name, 'visible' => 1, 'visibleoncoursepage' => 0,
        'intro' => '', 'introformat' => FORMAT_HTML, 'content' => $html, 'contentformat' => FORMAT_HTML,
        'display' => 0, 'printintro' => 0, 'printlastmodified' => 0, 'revision' => 1,
    ], $course);
    get_file_storage()->create_file_from_pathname([
        'contextid' => context_module::instance($data->coursemodule)->id, 'component' => 'mod_page',
        'filearea' => 'content', 'itemid' => 0, 'filepath' => '/', 'filename' => basename($image),
    ], $image);
}
$cm = $DB->get_record('course_modules', $key, '*', MUST_EXIST);
$page = $DB->get_record('page', ['id' => $cm->instance, 'course' => SITEID], '*', MUST_EXIST);
$context = context_module::instance($cm->id);
$file = get_file_storage()->get_file($context->id, 'mod_page', 'content', 0, '/', basename($image));
if ($page->name !== $name || $page->content !== $html || !$file ||
        hash('sha256', $file->get_content()) !== hash_file('sha256', $image)) {
    throw new RuntimeException('Page or image differs from the repository');
}
if (!$cm->visible && !$verify) {
    set_coursemodule_visible($cm->id, 1, 0);
}
if (!$DB->get_field('course_modules', 'visible', $key, MUST_EXIST)) {
    throw new RuntimeException('Episode is still hidden');
}
$transaction->allow_commit();
echo "Verified visible page: {$CFG->wwwroot}/mod/page/view.php?id={$cm->id}\n";
