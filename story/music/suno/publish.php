<?php
// On the Moodle host: php story/music/suno/publish.php [--verify]
// Creates (if missing) or updates the "As Long as She Likes — Suno 6.1" Moodle Page
// (idnumber = 'silver-tongue-suno-61') in the free Open Bench course (shortname open-bench),
// from moodle-page.html in this folder. Idempotent. Never touches any other page or course.
if (PHP_SAPI !== 'cli') {
    exit;
}
define('CLI_SCRIPT', true);
require '/var/www/moodle/config.php';
require_once $CFG->dirroot . '/course/lib.php';
require_once $CFG->dirroot . '/mod/page/lib.php';
\core\session\manager::set_user(get_admin());

$name = 'As Long as She Likes — Suno 6.1';
$idnumber = 'silver-tongue-suno-61';
$courseshort = 'open-bench';
$sectionname = 'Suno 6.1 — songs 🎵';
$sectionsummary = 'Suno 6.1 is a cloud AI, not a local AI. These music styles are new to me and young people love them, so to give every style the fairest chance, I made this song first in Suno 6.1 — to hear each style at its best quality and get to know it. After that, I will take only the styles I like the most (not all of them) and make them with local AI on my own computer, so we can compare. The lyrics are the same for every version. Under each video is the exact style script that was used to make it, fully visible and with a one-click copy button. 🎵';

$html = file_get_contents(__DIR__ . '/moodle-page.html');
if ($html === false || trim($html) === '') {
    throw new RuntimeException('Missing moodle-page.html in this folder');
}

$course = $DB->get_record('course', ['shortname' => $courseshort], '*', MUST_EXIST);
$verify = ($argv[1] ?? '') === '--verify';
$cm = $DB->get_record('course_modules', ['course' => $course->id, 'idnumber' => $idnumber]);

$section = null;
foreach ($DB->get_records('course_sections', ['course' => $course->id], 'section ASC') as $s) {
    if ($s->name === $sectionname) {
        $section = $s;
        break;
    }
}
if (!$section && $cm) {
    $section = $DB->get_record('course_sections', ['id' => $cm->section]);
}
if ($section && ($section->name !== $sectionname || $section->summary !== $sectionsummary)) {
    if ($verify) {
        throw new RuntimeException('Section name or summary differs from repository');
    }
    $section->name = $sectionname;
    $section->summary = $sectionsummary;
    $section->summaryformat = FORMAT_HTML;
    $DB->update_record('course_sections', $section);
    rebuild_course_cache($course->id, true);
    purge_all_caches();
    echo "Updated section {$sectionname}\n";
}

if (!$cm) {
    if ($verify) {
        throw new RuntimeException('Suno 6.1 Moodle page does not exist yet');
    }
    if (!$section) {
        $sections = $DB->get_records('course_sections', ['course' => $course->id], 'section ASC');
        $section = course_create_section($course->id, count($sections));
        $section->name = $sectionname;
        $section->summary = $sectionsummary;
        $section->summaryformat = FORMAT_HTML;
        $DB->update_record('course_sections', $section);
        echo "Created section {$sectionname}\n";
    }
    $module = $DB->get_record('modules', ['name' => 'page'], '*', MUST_EXIST);
    $cm = (object)[
        'course' => $course->id, 'module' => $module->id, 'instance' => 0,
        'section' => 0, 'idnumber' => $idnumber,
        'visible' => 1, 'visibleoncoursepage' => 1, 'added' => time(),
        'completion' => 0, 'completionview' => 0, 'completionexpected' => 0,
        'showdescription' => 0, 'groupmode' => 0, 'groupingid' => 0,
    ];
    $cm->id = add_course_module($cm);
    $data = (object)[
        'course' => $course->id, 'name' => $name, 'intro' => '', 'introformat' => FORMAT_HTML,
        'content' => $html, 'contentformat' => FORMAT_HTML,
        'legacyfiles' => 0, 'legacyfileslast' => null,
        'display' => 0, 'displayoptions' => serialize(['printintro' => 0, 'printlastmodified' => 0]),
        'revision' => 1, 'timemodified' => time(), 'coursemodule' => $cm->id,
        'printintro' => 0, 'printlastmodified' => 0,
    ];
    $data->id = page_add_instance($data, null);
    $cm->instance = $data->id;
    $cm->visible = 1;
    $cm->visibleoncoursepage = 1;
    $cm->idnumber = $idnumber;
    $DB->update_record('course_modules', $cm);
    course_add_cm_to_section($course->id, $cm->id, $section->section);
    rebuild_course_cache($course->id, true);
    purge_all_caches();
    echo "Created page\n";
} else {
    $page = $DB->get_record('page', ['id' => $cm->instance, 'course' => $course->id], '*', MUST_EXIST);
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
        rebuild_course_cache($course->id, true);
        purge_all_caches();
        echo "Updated page\n";
    }
}

$cm = $DB->get_record('course_modules', ['course' => $course->id, 'idnumber' => $idnumber], '*', MUST_EXIST);
$page = $DB->get_record('page', ['id' => $cm->instance, 'course' => $course->id], '*', MUST_EXIST);
if ($page->name !== $name || $page->content !== $html) {
    throw new RuntimeException('Page does not match repository');
}
if (!$cm->visible || !$cm->visibleoncoursepage) {
    throw new RuntimeException('Page is hidden');
}
$section = $DB->get_record('course_sections', ['id' => $cm->section], '*', MUST_EXIST);
if ($section->name !== $sectionname) {
    throw new RuntimeException('Page is not in the songs section');
}
echo "Verified page: {$CFG->wwwroot}/mod/page/view.php?id={$cm->id}\n";
