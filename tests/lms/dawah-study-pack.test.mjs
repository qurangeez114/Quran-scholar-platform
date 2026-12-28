import test from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
const source=readFileSync(new URL('../../accounts/dawah-study-pack.js',import.meta.url),'utf8');
const {DAWAH_PACK,installDawahDraft}=await import('data:text/javascript;base64,'+Buffer.from(source).toString('base64'));
const actor='instructor-a';
function fixture(){
  const courses=[],lessons=[],assignments=[],writes=[];
  const api={
    getCourses:async()=>courses,
    createCourse:async(title,description,opts)=>{
      assert.deepEqual(opts,{visibility:'private',faculty_reuse_enabled:false,tuition_type:'free'});
      const c={id:'c'+(courses.length+1),title,description,created_by:actor,is_published:false,visibility:opts.visibility};
      courses.push(c);writes.push(['course',c.id]);return c;
    },
    getLessonsByCourse:async id=>lessons.filter(l=>l.course_id===id),
    createLesson:async(course_id,title,lesson_order,{lesson_type,content})=>{
      const l={id:'l'+(lessons.length+1),course_id,title,lesson_order,lesson_type,content};
      lessons.push(l);writes.push(['lesson',l.id]);return l;
    },
    getAssignmentsForLessons:async ids=>assignments.filter(a=>ids.includes(a.lesson_id)),
    saveAssignment:async(lesson_id,{instructions})=>{
      assert.ok(instructions);
      assignments.push({id:'a'+(assignments.length+1),lesson_id,instructions});writes.push(['assignment',lesson_id]);
    }
  };
  return {api,courses,lessons,assignments,writes};
}
test('Learning pack has source-scoped lessons, explicit attribution and a substantial assignment',()=>{
  assert.equal(DAWAH_PACK.lessons.length,5);
  assert.equal(DAWAH_PACK.outcomes.length,4);
  assert.match(DAWAH_PACK.lessons[0].content,/PDF, page 3/);
  assert.match(DAWAH_PACK.lessons[1].content,/PDF page 4/);
  assert.match(DAWAH_PACK.lessons[2].content,/PDF pages 4–6/);
  assert.match(DAWAH_PACK.lessons[3].content,/ungraded self-check/);
  assert.equal(DAWAH_PACK.lessons[4].type,'assignment');
  assert.match(DAWAH_PACK.lessons[4].instructions,/bibliography/);
  assert.ok(!DAWAH_PACK.lessons.some(l=>l.type==='quiz'),'Do not bundle a publicly inspectable grading key');
});
test('Creates five lessons, actual assignment instructions, and leaves the course unpublished/private',async()=>{
  const f=fixture(),progress=[];
  const done=await installDawahDraft(f.api,actor,(n,total,id)=>progress.push([n,total,id]));
  assert.deepEqual(done,{courseId:'c1',added:5,total:5});
  assert.equal(f.courses[0].is_published,false);
  assert.equal(f.courses[0].visibility,'private');
  assert.deepEqual(f.lessons.map(l=>l.lesson_order),[1,2,3,4,5]);
  assert.equal(f.assignments.length,1);
  assert.equal(f.assignments[0].lesson_id,'l5');
  assert.equal(progress.length,5);
});
test('Retry of unchanged draft writes nothing and never replaces saved assignment instructions',async()=>{
  const f=fixture();
  await installDawahDraft(f.api,actor);
  f.assignments[0].instructions='Instructor-specific assignment instructions';
  f.writes.length=0;
  const result=await installDawahDraft(f.api,actor);
  assert.equal(result.added,0);
  assert.deepEqual(f.writes,[]);
  assert.equal(f.assignments[0].instructions,'Instructor-specific assignment instructions');
});
test('Interrupted lesson creation resumes missing lessons without duplicates',async()=>{
  const f=fixture(),original=f.api.createLesson;
  f.api.createLesson=async(...args)=>{if(args[2]===3)throw Error('network error');return original(...args);};
  await assert.rejects(installDawahDraft(f.api,actor),/network error/);
  assert.equal(f.lessons.length,2);
  f.api.createLesson=original;
  const result=await installDawahDraft(f.api,actor);
  assert.equal(result.added,3);assert.equal(f.courses.length,1);assert.equal(f.lessons.length,5);
});
test('Interrupted assignment instructions can be resumed without recreating lesson',async()=>{
  const f=fixture(),original=f.api.saveAssignment;
  f.api.saveAssignment=async()=>{throw Error('assignment failed');};
  await assert.rejects(installDawahDraft(f.api,actor),/assignment failed/);
  assert.equal(f.lessons.length,5);
  f.api.saveAssignment=original;
  const result=await installDawahDraft(f.api,actor);
  assert.equal(result.added,0);assert.equal(f.assignments.length,1);
});
test('Published, changed or duplicate courses are not changed',async()=>{
  for(const mutate of [
    f=>f.courses[0].is_published=true,
    f=>f.courses[0].visibility='public',
    f=>f.courses[0].description='Edited description',
    f=>f.courses.push({...f.courses[0],id:'duplicate'}),
    f=>f.lessons[0].content='Edited lesson',
    f=>f.lessons.push({...f.lessons[0],id:'duplicate'})
  ]){
    const f=fixture();await installDawahDraft(f.api,actor);mutate(f);f.writes.length=0;
    await assert.rejects(installDawahDraft(f.api,actor));
    assert.deepEqual(f.writes,[]);
  }
});
test('No authenticated actor means no calls; another instructor draft is not modified',async()=>{
  const f=fixture();await assert.rejects(installDawahDraft(f.api,''));assert.equal(f.writes.length,0);
  f.courses.push({id:'foreign',created_by:'other',title:DAWAH_PACK.title,description:DAWAH_PACK.description,is_published:false,visibility:'private'});
  const result=await installDawahDraft(f.api,actor);
  assert.notEqual(result.courseId,'foreign');
  assert.ok(f.lessons.every(l=>l.course_id===result.courseId));
});
test('Instructor UI requires auth before import and course manager links to it',()=>{
  const page=readFileSync(new URL('../../admin/dawah-study-pack.html',import.meta.url),'utf8');
  const admin=readFileSync(new URL('../../admin/courses.html',import.meta.url),'utf8');
  assert.match(page,/await requireTeachingAccess\(\)/);
  assert.match(page,/await supabase.auth.getUser\(\)/);
  assert.match(page,/const actor=await instructor\(\)/);
  assert.match(page,/id="install" disabled/);
  assert.match(page,/installDawahDraft\(api,actor/);
  assert.match(admin,/href="\/admin\/dawah-study-pack.html"/);
});
