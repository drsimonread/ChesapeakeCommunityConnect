# Reports: Templates and Examples

At the end of every iteration, each member of the team writes a short "bi-weekly report" and hands it in through Blackboard, on the Monday the iteration ends, and the team together writes one "iteration report". This folder holds a template to copy for each kind of report, and a filled-in example of each.

| Report | Who writes it | Template | Example |
|---|---|---|---|
| Bi-weekly report | Every student | [template](bi-weekly-report-student-template.md) | [example](bi-weekly-report-student-example.md) |
| Project lead's bi-weekly report | The project lead | [template](bi-weekly-report-project-lead-template.md) | [example](bi-weekly-report-project-lead-example.md) |
| QA lead's bi-weekly report | The QA lead | [template](bi-weekly-report-qa-lead-template.md) | [example](bi-weekly-report-qa-lead-example.md) |
| Iteration report | The team | [template](iteration-report-template.md) | [example](iteration-report-example.md) |

The examples all come from one invented project, "Shelfmark" (a town library's website for borrowing books), so that nothing in them can be copied into a real report; the people in them are invented too. The examples describe one iteration from four points of view, so reading them side by side shows what each report is for: the student's says what one person did; the project lead's says how the iteration is going and who needs help; the QA lead's says what the tests show; the iteration report says what the team as a whole achieved.

The iteration report is the exception to everything below: it names nobody, so it is committed, in [`Documentation/IterationReports`](../IterationReports/readme.md), which says how to write it.

BEWARE: a filled-in bi-weekly report never goes into this repository. The repository is public, and a report names people and says how their work is going; the project lead's report says who has stalled. Think of the difference between a blank form on the counter, which anyone may pick up, and the form you have filled in, which goes in an envelope to one person. So you write your report on your laptop, outside the repository, as the steps below describe, and it reaches your instructor only through Blackboard.

## Write and hand in your bi-weekly report

1. In a web browser on your laptop, open the template for your report from the table above.
2. Click the **Download raw file** button (a downward arrow, above the top-right corner of the file's text). The template is saved in your laptop's **Downloads** folder.
3. Rename the downloaded file so that it says whose report it is and for which iteration, for example `bi-weekly-report-2-jdoe.md`.
4. Open the file in VS Code on your laptop (**File**, then **Open File...**). Do not connect to your VM first: the file stays on your laptop.
5. Replace everything in square brackets with your own answers. The example shows how much to write.
6. Save the file (**Ctrl+S** on Windows, **Cmd+S** on macOS).
7. In Blackboard, open the bi-weekly report assignment for the iteration and upload the file.
8. If the template says to, email a copy to your team's leads. The project lead's report is not emailed to anyone.

Notice that the file is never copied to your VM, so `git` never sees it and it cannot be committed by mistake.

## If something goes wrong

**`git status` lists a report.** A filled-in report has been saved inside the repository. Move it out (to your laptop, or to your home folder on the VM), and check that `git status` no longer lists it. Never `git add` it.

**A report has been committed, or pushed.** Tell your instructor straight away. Removing the file in a later commit does not remove it from the repository's history, so do not try to tidy it up yourself.

**`git status` says a template is "modified".** You filled in the template itself. Save your answers to a file on your laptop, then type `git checkout -- Documentation/Reports` and press **Enter** or **Return** to put the templates back as they were.

**I cannot find the Download raw file button.** Click **Raw** instead, then save the page from your browser's **File** menu, with a name ending in `.md`.

---

*Prepared by Simon Read with help from Claude Fable 5.2, an AI model made by Anthropic.*
