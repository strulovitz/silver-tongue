<?php
// On the Moodle host: php story/episodes/002/rehearse/publish.php [--verify]
// Updates the live Episode 002 page from moodle-page.html (built by page.py).
// Idempotent. Never creates the page and never touches the overview comic.
if (PHP_SAPI !== 'cli') {
    exit;
}
define('CLI_SCRIPT', true);
require '/var/www/moodle/config.php';
require_once $CFG->dirroot . '/course/lib.php';
\core\session\manager::set_user(get_admin());

$name = 'Silver Tongue - Episode 002: What If You Could Rehearse Tomorrow?';
$cm = $DB->get_record('course_modules', ['course' => SITEID, 'idnumber' => 'silver-tongue-002'], '*', MUST_EXIST);
$page = $DB->get_record('page', ['id' => $cm->instance, 'course' => SITEID], '*', MUST_EXIST);

$overview = $DB->get_field('page', 'id', ['course' => SITEID, 'name' => 'Silver Tongue - The Overview Comic'], MUST_EXIST);
$overviewcm = get_coursemodule_from_instance('page', $overview, SITEID, false, MUST_EXIST);
$overviewurl = (new moodle_url('/mod/page/view.php', ['id' => $overviewcm->id]))->out(false);

$html = file_get_contents(__DIR__ . '/moodle-page.html');
if ($html === false || trim($html) === '') {
    throw new RuntimeException('Missing moodle-page.html');
}
$ep3cm = $DB->get_record('course_modules', ['course' => SITEID, 'idnumber' => 'silver-tongue-003'], '*', MUST_EXIST);
$ep3url = (new moodle_url('/mod/page/view.php', ['id' => $ep3cm->id]))->out(false);
$html = str_replace('OVERVIEW_URL', $overviewurl, $html);
$html = str_replace('EPISODE_003_URL', $ep3url, $html);
if (str_contains($html, 'OVERVIEW_URL') || str_contains($html, 'EPISODE_003_URL')) {
    throw new RuntimeException('Unresolved page URL placeholder');
}

$changed = $page->name !== $name || $page->content !== $html;
$verify = ($argv[1] ?? '') === '--verify';
if ($changed && $verify) {
    throw new RuntimeException('Page differs from the repository');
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

$cm = $DB->get_record('course_modules', ['course' => SITEID, 'idnumber' => 'silver-tongue-002'], '*', MUST_EXIST);
$page = $DB->get_record('page', ['id' => $cm->instance, 'course' => SITEID], '*', MUST_EXIST);
if ($page->name !== $name || $page->content !== $html) {
    throw new RuntimeException('Page does not match the repository');
}
if (!$cm->visible) {
    throw new RuntimeException('Page is hidden');
}
echo "Verified page: {$CFG->wwwroot}/mod/page/view.php?id={$cm->id}\n";
