---
title: 'I Was Still Mocking AI Video Editing in January'
description: '75 replies, 55 people. Drop the author and 54 remain, one vote each. 29 judged, 16 only asked how, 9 never took the post.'
pubDate: '2026-12-14'
heroImage: '../../assets/cover-v2ex-mocked-ai-video-editing-en.jpg'
tags: ['LLM', '工具']
lang: en
translationKey: 'v2ex-mocked-ai-video-editing'
---

Source: [I was still mocking people who edit video with AI](https://www.v2ex.com/t/1264289) (jko123, OpenAI node, 75 replies, 55 people. Posted 2026-12-13 15:40, last reply 12-14 15:25, 11,334 clicks in the page stats. Times are CST.)

The post is three lines. In January he was still mocking people who edit video with AI, because he thought it burned tokens and was not worth it. Now, on Astra 6.3, it feels smooth, the result is good, and he says he does not even need an editor. AI moved too fast.

The thread filled up in a day. At fetch time there were 75 replies. The last one landed at 3:25 p.m. the next day. It may not be finished.

## 54 people, one vote each

![The timeline is still there. The hands can stop.](../../assets/inline-v2ex-mocked-ai-video-editing-01.jpg)

The author wrote 7 of the 75 replies. He added a few things later: the model can turn source code into a software intro and the result is fine; do not prescribe transitions, that boxes it in; older models had bad taste. He also admitted he can no longer review code. In January he still insisted on reading every diff in VS Code. Those 7 replies stay out of the crowd count.

That leaves 54 people. If someone wrote more than once, only the heaviest sentence counts. Every thanks count is zero. This thread has no winner by likes.

| What they did | People |
|---------------|--------|
| Made a judgment | 29 |
| Only asked how | 16 |
| Never took the post | 9 |

The 29 judgments split like this.

| Main line | People |
|-----------|--------|
| This kind of video, it can cut | 6 |
| The speed hits other knowledge work | 6 |
| They judged the people first | 6 |
| Big footage, vlogs, or you still need the app | 5 |
| The token bill | 4 |
| The editing-software business is in trouble | 2 |

6 + 6 + 6 + 5 + 4 + 2 = 29. 29 + 16 + 9 = 54.

```mermaid
xychart-beta
  title "29 people, one line each"
  x-axis ["Can cut", "Other work", "The people", "Footage or app", "Tokens", "Apps die"]
  y-axis "People" 0 --> 8
  bar [6, 6, 6, 5, 4, 2]
```

Day one brought 35 replies, 10 in the afternoon and 25 at night. Day two brought 40: 4 after midnight, 29 in the morning, 7 in the afternoon. The 9 a.m. hour alone was 14 replies.

## Six say it can cut. Three showed a video.

Haku has been doing this for two months. The first video was manual, the second half-automatic, the third needed no hands. He makes game videos, tens of gigabytes of footage. The path is a CapCut skill, and the model also drives the computer itself. He still nudges the cut by hand at the end. He put a number on the quota: Pro 100, about 10% a run. His own cut used to take 7 or 8 hours. This takes under an hour. He was on Astra 6.2, one step behind the 6.3 in the post.

unco020511 tried it because of the thread. A product intro, two rounds of talk, dropped into a group chat. People said it was basically usable. Voiceover, subtitles, speed, transitions: for the simple version of those, he thinks CapCut can stay closed. Two or three minutes, 0.16M tokens. He called the cost frighteningly low.

znedyrk was earlier. He already thought 5.6 was fine, maybe at a low frame rate, and you could also have it call CapCut. His current pass cuts shake and dead footage, then CapCut, and he says the job is ninety percent done.

Those three match the word "smooth." They do not all match "you do not even need an editor." Haku and znedyrk still finish inside CapCut. The hands are what left. The person who said the app itself can go is unco020511, and he drew a circle around it: at least the simple cut.

Three more people never posted a finished piece. The sentence still leaned the same way. FaustinaD said throw a video tutorial at Codex, it learns, and once it has learned it can cut. evan9527 answered "how do you feed it tens of gigabytes": Gemini's full multimodal pass, analyze a proxy first. myon thinks Astra is stronger at video than at code, on multimodal understanding and the taste it has now.

soresolitudee's line, "I have not even learned editing, and now I do not have to?", stays out of the six. He left it as a question.

## Five people held the scope

![Five hours of footage is not a script](../../assets/inline-v2ex-mocked-ai-video-editing-02.jpg)

MYDB does not call this the job. Several terabytes of a real shoot, and he asks how AI is supposed to cut that. Closer to home: a ten-minute influencer vlog shot from five hours of raw. As far as he can see, AI still cannot do it. Otherwise the quote for that cut would not sit at 1,000 yuan.

kvchiu agreed. A vlog and a software promo are both "editing," and they are far apart. The people who show up to talk are mostly the ones who caught the dividend. The ones who burned tokens, posted for a while, and got nothing, go quiet.

Rache1 split the formats. This is the clearest passage in the thread. A script turned into a video is fine: the model can read the script and pick footage. Talking-head videos were already possible, matching vaguely related pictures to the voice. Tech explainers can be left to it. Interviews might be auto-cut. A personal travel vlog, he has not seen work. Most of that footage has no context. It is just pictures. Without something like gyroscope data, asking a multimodal model to infer the shot on its own feels like a stretch. Insta360 and DJI one-tap templates, used for short clips, look all right to him.

XTTX's path is DaVinci Resolve Studio over MCP, and HyperFrame when the piece has to come out as a mov. oldManNewThought asked the obvious question: if you do not call CapCut, does it go download ffmpeg? After XTTX answered, he closed the loop. That is still editing through the app. Someone upstairs had said the app was no longer required.

So the thread actually contains two pipelines. Talk to the model and the piece comes back in the chat. That is the author, and that is unco020511. Or the model drives CapCut or DaVinci. That is Haku, and that is XTTX. znedyrk touches both: the model does the rough pass, CapCut holds the finish. oldManNewThought is stuck on the word. Driving the app is not the same as leaving the app.

## Four people do not agree about the bill

![Code is what burns the quota](../../assets/inline-v2ex-mocked-ai-video-editing-03.jpg)

The January mockery was not "it cuts badly." It was "it wastes tokens."

win8en flipped it. From his recent use, code is what burns tokens. Video is cheap, and Neon is cheap to an extreme. He called the old view a bias. AEDaydreamer tried Neon, found the understanding high, and compared with the energy of cutting it himself: it did not feel expensive. MarcusCliff offered a mechanism. Code means you keep writing. A video is a little writing, then a long run.

lovelyxiaod is on the other side. He is also running Astra and Gemini on audio and video, and it feels very expensive. On code, Astra barely moves his quota.

They are not describing the same piece, or the same habit. The cheap side has numbers. Haku's run is about a tenth of Pro 100. unco020511's two or three minutes cost 0.16M tokens. The expensive side is a felt cost, with no footage size and no format attached. Nobody in the thread ran the same source both ways.

## Fourteen people heard a different post

Six of them heard the speed, and took it past video. lsls931011 remembered the older programmers on the site who said AI could not replace embedded work or hardware, and who mocked the people using it. He thinks it hits every kind of knowledge work. renyixu used his own year. Last year he still reviewed every line the model wrote. Now he does not look. It goes straight to the test environment. BeforeTooLate said video is a small lane. What made AI feel unbounded, to him, was OpenAI's recent math proofs. dcdlove has watched it read lips and handwriting, and asked what is left. wanguorui123 wrote that plenty of people still think it cannot, while it already beats most people. nuo7mi7 was answering a joke, and the line itself is straight: it will take down every knowledge worker who looks down on it, equally.

Six judged the people and left the footage alone. herozhang said the valuable part is that the author corrected himself. More people will stay stubborn. wqhui said leave the old mockery alone. AI really was weaker then. Few people saw what was coming. Ordinary people just catch up. VeryZero and alsas, almost a day apart, said nearly the same sentence: old-school programming is still around, and that is normal. gaodavin54 answered VeryZero. Those people are proud of it. They say AI-written stuff cannot get into a government office. Then he added that, well, that part is true. 635925926 asked whether the two can simply coexist.

![CapCut beat Adobe. Now both are being asked.](../../assets/inline-v2ex-mocked-ai-video-editing-04.jpg)

Two people buried the editing-software business. bixinhaner's timeline is short. Last year CapCut, on AI assist and on non-professionals, beat Adobe until Adobe could not find north. This year he watches both of them walk toward the grave. zerovoid added a cut. ByteDance has its own video models, so the parent company is not the one in trouble. The companies that only make editors are. His next reply changed the subject to people: programmers adopted it fast, and the hardest mouths belong to illustrators, still commenting "corpse blocks, no soul" under AI video. That second reply does not get a second vote.

mightofcode wrote one line: have we already killed CapCut? It is a question, so it sits with the sixteen below.

## Sixteen people only wanted the method

This is the largest single bucket. They did not pick a side.

Ten of them asked the same thing in different words. Hand it the video, or let it drive an editor. thinkm also asked whether outdoor vlog footage can be left to free play. The author told him to be bold and not to specify transitions. labay chased Haku: computer use, chat, or a skill? Haku's answer is above: a CapCut skill, plus the model driving the machine. TirionHo asked whether the high-quality frames are a local model rendering, with the AI only operating it. SalmonDaze bought a Pocket 4, shot a vlog, got lazy, and asked whether DeepSeek can cut it fast. He has footage. He has no verdict.

Four asked about quota and size. What do you do with tens of gigabytes, how much does one run cost, how big was the file. RangerWolf has barely made video and asked win8en for the short version.

Two lines are questions and stay questions. mightofcode on CapCut. soresolitudee on whether the craft is already skippable.

## Nine people never took the sentence

Vesc tried an LTX model for removing mosaic and called the result stunning, then posted two repos, jasna and kukkiri, and said the second one is fully free. coollex reported a version number, 0.13.1. likooo125802023 asked for a tutorial. Those three are on a neighboring video skill. A demosaic that works is not a travel vlog that cuts itself. Their votes stay out of the table.

DawnMoon told the author to have GPT rebuild his input method. One of the author's replies was full of typos; the next one corrected it into "generate the software intro from the source." vipfts asked why humanity had not been replaced yet, and a few hours later said that if he waits a few more years he will be impotent. fdm pasted a note about iCloud plus Google Photos backup, then said he had posted in the wrong thread. callmejoejoe was amazed that the node tag was so accurate. a56143575 repeated half the title. vioulo asked for a source of video footage.

## The three sentences the thread actually split

"It wastes tokens" was not overturned as a group, and it was not saved as a group. The people who find it cheap brought a piece and a number. The person who finds it expensive brought a feeling. The missing thing is the same footage run both ways.

"You do not need an editor" got said in full for a simple product video. Game videos and a pile of dead takes take the other road: the model does the rough work, CapCut finishes, or the model drives CapCut and DaVinci directly.

Travel vlogs and multi-terabyte shoots were held down by the three people who spelled that out. Scripts, talking heads, product intros, and game videos already have someone in the thread who shipped one.

More people asked how than picked any single judgment. The method in this thread is clearer than the attitude. The people who want to try it are already asking for steps. The steps, inside the thread, are split.

The node's own note says not to paste AI-generated text into a reply. The post is about handing the finished piece to a model.

## Related posts

- [[v2ex-ai-equalizer-or-power|Does AI Equalize People, or Concentrate Power?]]
- [[v2ex-ai-not-equal|AI Did Not Make Programmers Equal]]
- [[v2ex-closed-source-future|Does Closed-Source Software Still Have a Future?]]
