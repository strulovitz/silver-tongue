<?php
// On the Moodle host: php story/episodes/003/publish.php [--verify]
// Creates (if missing) or updates the public stealth Episode 003 Moodle Page
// (idnumber = 'silver-tongue-003') from moodle-page.html (built by page.py).
// Idempotent. Never touches Episode 001 or Episode 002.
if (PHP_SAPI !== 'cli') {
    exit;
}
define('CLI_SCRIPT', true);
require '/var/www/moodle/config.php';
require_once $CFG->dirroot . '/course/lib.php';
require_once $CFG->dirroot . '/mod/page/lib.php';
\core\session\manager::set_user(get_admin());

$name = 'Silver Tongue - Episode 003: The App That Saves Generation-Z From AI';
$idnumber = 'silver-tongue-003';

$overviewid = $DB->get_field('page', 'id', ['course' => SITEID, 'name' => 'Silver Tongue - The Overview Comic'], MUST_EXIST);
$overviewcm = get_coursemodule_from_instance('page', $overviewid, SITEID, false, MUST_EXIST);
$overviewurl = (new moodle_url('/mod/page/view.php', ['id' => $overviewcm->id]))->out(false);

$ep2cm = $DB->get_record('course_modules', ['course' => SITEID, 'idnumber' => 'silver-tongue-002'], '*', MUST_EXIST);
$ep2url = (new moodle_url('/mod/page/view.php', ['id' => $ep2cm->id]))->out(false);

$html = file_get_contents(__DIR__ . '/moodle-page.html');
if ($html === false || trim($html) === '') {
    throw new RuntimeException('Missing moodle-page.html (run python3 -B page.py first)');
}
$html = str_replace(['OVERVIEW_URL', 'EPISODE_002_URL'], [$overviewurl, $ep2url], $html);
if (str_contains($html, 'OVERVIEW_URL') || str_contains($html, 'EPISODE_002_URL')) {
    throw new RuntimeException('Unresolved URL placeholder in moodle-page.html');
}

$verify = ($argv[1] ?? '') === '--verify';
$cm = $DB->get_record('course_modules', ['course' => SITEID, 'idnumber' => $idnumber]);

if (!$cm) {
    if ($verify) {
        throw new RuntimeException('Episode 003 Moodle page does not exist yet');
    }
    set_config('allowstealth', 1);
    $section = $DB->get_record('course_sections', ['course' => SITEID, 'section' => 1], '*', MUST_EXIST);
    $module = $DB->get_record('modules', ['name' => 'page'], '*', MUST_EXIST);
    $cm = (object)[
        'course' => SITEID, 'module' => $module->id, 'instance' => 0,
        'section' => 0, 'idnumber' => $idnumber,
        'visible' => 1, 'visibleoncoursepage' => 0, 'added' => time(),
        'completion' => 0, 'completionview' => 0, 'completionexpected' => 0,
        'showdescription' => 0, 'groupmode' => 0, 'groupingid' => 0,
    ];
    $cm->id = add_course_module($cm);
    $data = (object)[
        'course' => SITEID, 'name' => $name, 'intro' => '', 'introformat' => FORMAT_HTML,
        'content' => $html, 'contentformat' => FORMAT_HTML,
        'legacyfiles' => 0, 'legacyfileslast' => null,
        'display' => 0, 'displayoptions' => serialize(['printintro' => 0, 'printlastmodified' => 0]),
        'revision' => 1, 'timemodified' => time(), 'coursemodule' => $cm->id,
        'printintro' => 0, 'printlastmodified' => 0,
    ];
    $data->id = page_add_instance($data, null);
    $cm->instance = $data->id;
    $cm->visible = 1;
    $cm->visibleoncoursepage = 0;
    $cm->idnumber = $idnumber;
    $DB->update_record('course_modules', $cm);
    course_add_cm_to_section(SITEID, $cm->id, $section->section);
    rebuild_course_cache(SITEID, true);
    purge_all_caches();
    echo "Created page\n";
} else {
    $page = $DB->get_record('page', ['id' => $cm->instance, 'course' => SITEID], '*', MUST_EXIST);
    $changed = $page->name !== $name || $page->content !== $html;
    if ($changed && $verify) {
        throw new RuntimeException('Page differs from repository moodle-page.html');
    }
    if ($changed) {
        $page->name = $name;
        $page->content = $html;
        $page->contentformat = FORMAT_HTML;
        $page->revision = ($page->revision ?? 1) + 1;
        $page->timemodified = time();
        $DB->update_record('page', $page);
        rebuild_course_cache(SITEID, true);
        purge_all_caches();
        echo "Updated page\n";
    }
}

$cm = $DB->get_record('course_modules', ['course' => SITEID, 'idnumber' => $idnumber], '*', MUST_EXIST);
$page = $DB->get_record('page', ['id' => $cm->instance, 'course' => SITEID], '*', MUST_EXIST);
if ($page->name !== $name || $page->content !== $html) {
    throw new RuntimeException('Page does not match repository');
}
if (!$cm->visible) {
    throw new RuntimeException('Page is hidden');
}
echo "Verified page: {$CFG->wwwroot}/mod/page/view.php?id={$cm->id}\n";
