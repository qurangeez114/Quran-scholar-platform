import test from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import vm from 'node:vm';

// Dependency-free smoke tests for our static HTML module pages. This does not
// replace manual browser testing with an enrolled student and instructor.
function html(path){return readFileSync(new URL('../'+path,import.meta.url),'utf8');}
function moduleJs(page){
  const match=page.match(/<script type="module">([\s\S]*?)<\/script>/);
  assert.ok(match,'Expected inline module script');
  return match[1].replace(/^\s*import\s+(?:\{[\s\S]*?\}|\w+)\s+from\s+['"][^'"]+['"];?/gm,'');
}
for (const path of ['admin/quiz-builder.html','admin/lesson-manager.html','lesson.html','course.html','admin/courses.html','student-dashboard.html']) {
 test(path+' parses as JavaScript',()=>{
   assert.doesNotThrow(()=>new vm.Script('(async function(){'+moduleJs(html(path))+'\n})'));
 });
}
test('Instructor can reach quiz builder from a quiz lesson',()=>{
 const p=html('admin/lesson-manager.html');
 assert.match(p,/quiz-builder\.html\?lesson=/);
 assert.match(p,/savedLesson = await createLesson/);
 assert.match(p,/savedLesson = await updateLesson/);
});
test('Video URL is separately editable without overwriting the description',()=>{
 const p=html('admin/lesson-manager.html');
 assert.match(p,/id="lessonVideoUrl"/);
 assert.match(p,/video_url:\s*type === 'video' \? videoUrl : null/);
 assert.match(p,/lesson\.content \|\| ''/);
});
test('Quiz builder saves answers, explanations, and 90% pass threshold',()=>{
 const p=html('admin/quiz-builder.html');
 assert.match(p,/id="passMark"[^>]*value="90"/);
 assert.match(p,/option_explanations/);
 assert.match(p,/variant-question/);
 assert.match(p,/\.from\('qh_quizzes'\)\.update/);
 assert.match(p,/\.from\('qh_quizzes'\)\.insert/);
});
test('Student must finish final reworded check before graded save',async()=>{
 const p=html('lesson.html');
 // The grading endpoint now receives a save flag; the old submitQuiz call no longer exists.
 // Exercise the actual save decision and RPC payload for all stage/preview combinations.
 const rule=p.match(/const saveAttempt = ([^;]+);/)?.[1];
 assert.ok(rule,'Expected server grading save decision');
 const decide=vm.runInNewContext('(preview,quizStage,hasReworded)=>('+rule+')');
 const begin=p.indexOf('async function gradeOnServer('),end=p.indexOf('function applyServerAnswers',begin);
 assert.ok(begin>=0&&end>begin);
 const calls=[];
 const grade=vm.runInNewContext(p.slice(begin,end)+';gradeOnServer;',{
   supabase:{rpc:async(name,args)=>{calls.push({name,args});return {data:{score:90}};}}
 });
 for(const [preview,stage,variants,expected] of [
   [false,'practice',true,false],[false,'final',true,true],[false,'practice',false,true],
   [true,'practice',true,false],[true,'final',true,false],[true,'practice',false,false]
 ]){
   assert.equal(decide(preview,stage,variants),expected);
   await grade('quiz1',['A'],stage,decide(preview,stage,variants));
   const {name,args}=calls.at(-1);
   assert.equal(name,'qh_grade_quiz');
   assert.equal(args.p_save,expected);
   assert.equal(args.p_stage,stage==='final'?'final':'original');
 }
 const callAt=p.indexOf('await gradeOnServer(currentQuiz.id, answersOriginal, quizStage, saveAttempt)');
 const practiceAt=p.indexOf("if (quizStage === 'practice' && hasReworded)",callAt);
 const finalAt=p.indexOf("newQuizAttempt('final')",practiceAt);
 const returnAt=p.indexOf('return;',finalAt);
 const progressAt=p.indexOf('await updateStudentProgress(',callAt);
 assert.ok(callAt>=0&&practiceAt>callAt&&finalAt>practiceAt&&returnAt>finalAt&&progressAt>returnAt,'Practice returns before saving lesson progress');
 assert.match(p,/passed \|\| Boolean\(existing\?\.completed\)/);
});
test('YouTube playback is tracked separately from earned completion',()=>{
 const p=html('lesson.html');
 assert.match(p,/enablejsapi=1/);
 assert.match(p,/monitorYouTubePlayback\(iframe,currentLesson\.id\)/);
 assert.match(p,/Skipping ahead does not count/);
 assert.match(p,/Course progress is saved when you press/);
});

test('Multimedia discussions use real schema and safe rendering',()=>{
 const lesson=html('lesson.html'),api=html('courses-api.js');
 assert.match(lesson,/id="discussionDialog"/);
 assert.match(lesson,/id="replyFile"/);
 assert.match(lesson,/createSignedUrl/);
 assert.match(lesson,/max-width:100%/);
 assert.doesNotMatch(lesson,/modal\.innerHTML/);
 assert.match(api,/user_id:auth\.user\.id/);
 assert.match(api,/qh_discussion_attachments/);
 assert.doesNotMatch(api,/qh_profiles\(first_name, last_name\)/);
});

 test('Student dashboard uses explicit tab targets, escaped course text and real certificate controls',()=>{
 const p=html('student-dashboard.html');
 assert.doesNotThrow(()=>new vm.Script('(async function(){'+moduleJs(p)+'\n})'));
 assert.doesNotMatch(p,/event\.target\.classList/);
 assert.match(p,/switchTab\('courses', this\)/);
 assert.match(p,/escapeHtml\(enrollment\.qh_courses/);
 assert.match(p,/data-download-certificate/);
 assert.doesNotMatch(p,/href="#" class="btn btn-secondary btn-small"/);
 assert.match(p,/if \(await checkAuth\(\)\)/);
 });

