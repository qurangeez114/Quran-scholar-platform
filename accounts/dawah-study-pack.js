// Original teaching notes based on the supplied Dawah Training PDF, PDF pages 3–6.
// No full book text, official translations, or private grading keys are distributed.
export const DAWAH_PACK = {
  title: 'Critical Study of Dawah Training — Unit 1: Foundations',
  description: 'QuranHikma teaching draft, Unit 1 v1. Critical reading of Bilal Philips, Dawah Training, Australian Islamic Library PDF, pages 3–6. Review sources and complete the syllabus before publication. This is an independent study guide, not the original book.',
  outcomes: [
    'Distinguish a text, its interpretation, and a claim made from it.',
    'Explain the distinction between individual and collective religious duties as presented by the author.',
    'Compare Islamic and Christian approaches to religious witness without misrepresenting either.',
    'Construct and evaluate a respectful, evidence-based response with references.'
  ],
  lessons: [
    {
      title: '1. What is daʿwah? Claims and evidence',
      type: 'text',
      content: `Assigned reading: Bilal Philips, Dawah Training, Australian Islamic Library PDF, page 3 (Introduction to Daʿwah). Read the assigned page in your authorized copy; these are independent teaching notes.

The author defines daʿwah as inviting people to Islam, and presents calling people to worship God alone as the central mission of the prophets. He appeals to Qur'an 12:108, 16:36, 28:87 and 41:33. He also introduces the spiritual reward for guiding others, citing a report from Sahih Muslim in footnote 1.

Claim audit:
• Locate each Qur'anic reference and read the surrounding verses. Identify its speaker, audience and instruction.
• Separate the author's definition, the theological assertion about all prophets, and the textual evidence used in support. A command within a religious text does not by itself establish the historical claim that every earlier prophet taught the same doctrine.
• Compare the author's definition with Matthew 28:19–20 and 1 Peter 3:15–16. These are Christian texts about making disciples and giving an account of one's hope. Identify similarities in purpose and differences in beliefs, rather than assuming that the traditions mean identical things by witness.
• A Muslim response may maintain that earlier prophets taught divine unity and that Islam restores that message. A Christian response can ask how this claim is established from the historical sources and how it accounts for the distinct claims of New Testament witness. Neither position should be presented as an established historical fact merely because it is asserted by a community.

Discussion: What additional evidence would make a historical claim about earlier prophets persuasive to a reader who does not already accept the Qur'an's authority?`
    },
    {
      title: '2. Reward, moral responsibility and sweeping claims',
      type: 'text',
      content: `Assigned reading: PDF page 4 (Virtues of Daʿwah and beginning of Obligation of Daʿwah).

The author uses reports attributed to Muhammad and Qur'an 6:160, 103:3 and 3:110 to describe the spiritual value of guiding others. He also associates the privileged status of the Muslim community with faith and moral conduct, and makes broad contemporary social and political claims.

Evidence exercise:
• Identify the reports in footnotes 2 and 4. Record the collection, the edition's numbering, and the wording you verify independently. Do not assume that numbering in another edition is identical.
• For Qur'an 3:110, distinguish the verse's description of a community from the author's broader conclusions about governance and social outcomes.
• Classify the book's statements as theological claims, textual interpretation, or empirical claims about society. Empirical claims require dated, independently checkable evidence; the book's examples alone do not establish them.
• Compare the Christian concept of witness and humility in Matthew 5:13–16 and 1 Peter 3:15–16. Ask how each tradition connects public testimony with ethical conduct.

Discussion: Can a community's conduct be evaluated independently of the truth of its theological claims? Explain why the distinction matters when responding to the author.`
    },
    {
      title: '3. Obligation, knowledge and respectful disagreement',
      type: 'text',
      content: `Assigned reading: PDF pages 4–6, section Obligation of Daʿwah, stopping before the next subsection on page 6.

The author cites Ibn Baaz to distinguish fard ʿayn (individual obligation) from fard kifayah (collective obligation). He argues that qualified people have a duty to call others to Islam and that the duty may become individual when too few people undertake it. His discussion appeals to Qur'an 5:67, 3:104, 16:125 and a report in footnote 9 about transmitting even a single verse. Page 6 also uses Qur'an 112 as an example of a message Muslims can share.

Critical reading:
• Compare 3:104 with 16:125. What is the addressee and scope of each? Identify where the author extends an instruction to a wider audience; an extension is an interpretation, not necessarily the verse's explicit wording.
• Read Qur'an 2:256 alongside 16:125. Discuss how voluntary persuasion, moral advice and religious freedom relate. These references invite comparison; they do not establish a complete account of Islamic law.
• Theologically, compare Qur'an 112 with John 1:1–18 and Matthew 28:19–20. Explain the difference between Islamic claims about divine unity and Christian claims about God and the Son. Use each tradition's own terminology. Do not treat disagreement as proof that one side is irrational.
• A Muslim response may distinguish invitation from compulsion and point to the author's knowledge requirement. A Christian response may defend voluntary witness while questioning the author's generalizations about other faiths.

Discussion: What makes an argument respectful, accurate and genuinely open to evaluation by someone from another tradition?`
    },
    {
      title: '4. Formative self-check: evaluate an argument',
      type: 'text',
      content: `This is an ungraded self-check, not a scored quiz or certification assessment. Discuss answers in class using the PDF and cited texts.

1. What definition of daʿwah does Philips give on PDF page 3? Which part of his account is a theological claim about earlier prophets?
2. What is the difference between fard ʿayn and fard kifayah in the author's discussion on pages 4–6? What condition does he give for individual responsibility?
3. Why is a claim about corruption or social outcomes different from a theological interpretation of Qur'an 3:110? What independent evidence would be needed?
4. Compare Qur'an 16:125 and 1 Peter 3:15–16. How do their approaches to religious witness resemble or differ from one another?
5. Give one fair Muslim response and one evidence-based Christian response to a claim in this reading. What evidence could help distinguish the competing interpretations?

Instructor: use the existing Quiz Builder to create a separate private scored assessment if needed. Do not use these publicly readable prompts as a confidential answer key.`
    },
    {
      title: '5. Written assignment: claim, context and response',
      type: 'assignment',
      content: 'Write a structured critical response to one significant claim from PDF pages 3–6. Review the assignment instructions and rubric.',
      instructions: `Submit 500–800 words in your own words. Select one claim from pages 3–6 of the assigned PDF.

1. Identify the author's claim and exact PDF page (20%).
2. Verify at least two textual references, distinguishing quotation, paraphrase and interpretation (25%).
3. Present the strongest fair Muslim response and a Christian or other scholarly counterargument. Explain the reasoning of both, with references (25%).
4. Evaluate which conclusions are supported, which are disputed, and what remains uncertain (20%).
5. Use respectful language and a clear bibliography (10%).

Do not invent quotations, sources or page numbers. Refer to the PDF rather than reproducing long excerpts. If a report's numbering or text cannot be independently verified, identify the limitation. Instructors should grade the quality of argument and evidence, not the student's religious affiliation.`
    }
  ]
};

// An instructor explicitly creates or resumes their own matching private draft.
// The adapter uses existing authenticated LMS calls; no service-role key or publication.
export async function installDawahDraft(api, actorId, onProgress = () => {}) {
  if (!actorId) throw Error('Sign in as an instructor first.');
  const title = DAWAH_PACK.title;
  const courses = await api.getCourses(false);
  if (!Array.isArray(courses)) throw Error('Course list unavailable. Nothing was imported.');
  const matches = courses.filter(c => c.created_by === actorId && c.title === title);
  if (matches.length > 1) throw Error('More than one matching course exists. Open Manage Courses to resolve duplicates.');
  let course = matches[0];
  if (course && (course.is_published !== false || course.visibility !== 'private' || course.description !== DAWAH_PACK.description)) {
    throw Error('A matching course exists but is published, not private, or has been edited. It was not changed.');
  }
  if (!course) {
    course = await api.createCourse(title, DAWAH_PACK.description, {visibility:'private', faculty_reuse_enabled:false, tuition_type:'free'});
  }
  if (!course?.id || course.created_by !== actorId || course.is_published !== false || course.visibility !== 'private') {
    throw Error('A private draft owned by your account could not be verified. Open Manage Courses before retrying.');
  }
  const lessons = await api.getLessonsByCourse(course.id);
  if (!Array.isArray(lessons)) throw Error('Lesson list unavailable. Open Manage Courses before retrying.');
  const existing = new Map();
  for (const lesson of lessons) {
    const i = Number(lesson.lesson_order)-1;
    const planned = DAWAH_PACK.lessons[i];
    if (!Number.isInteger(i) || !planned || existing.has(i) ||
        lesson.title !== planned.title || lesson.lesson_type !== planned.type ||
        lesson.content !== planned.content) {
      throw Error('This draft has different or edited lesson content. No existing lessons were changed.');
    }
    existing.set(i,lesson);
  }
  let added = 0;
  for (const [i,planned] of DAWAH_PACK.lessons.entries()) {
    let lesson = existing.get(i);
    if (!lesson) {
      lesson = await api.createLesson(course.id, planned.title, i+1, {lesson_type:planned.type,content:planned.content});
      if (!lesson?.id || lesson.course_id !== course.id) throw Error('Lesson save could not be verified. Open Manage Courses before retrying.');
      added++;
    }
    if (planned.type === 'assignment') {
      const assignments = await api.getAssignmentsForLessons([lesson.id]);
      if (!Array.isArray(assignments)) throw Error('Assignment list unavailable.');
      if (!assignments.some(a => a.lesson_id === lesson.id)) {
        await api.saveAssignment(lesson.id,{instructions:planned.instructions});
      }
    }
    onProgress(i+1,DAWAH_PACK.lessons.length,course.id);
  }
  return {courseId:course.id,added,total:DAWAH_PACK.lessons.length};
}
