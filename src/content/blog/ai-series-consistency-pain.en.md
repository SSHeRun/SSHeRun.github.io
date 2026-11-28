---
title: 'The real pain of AI series production isn’t beauty — it’s “is that still the same person?”'
description: 'A long write-up treats character and scene continuity as spatial data, not another prompt lottery. Drift across shots is what kills an AI series.'
pubDate: '2026-11-11'
heroImage: '../../assets/cover-ai-series-consistency-pain-en.jpg'
tags: ['LLM', '工具']
lang: en
translationKey: 'ai-series-consistency-pain'
---

> Source: [How I'm handling character + scene consistency…](https://www.reddit.com/r/aivideomaking/comments/1xo7upe/how_im_handling_character_scene_consistency/) (r/aivideomaking, ~50 upvotes / 32 comments)

An 8-second AI clip is a beauty contest. An episode, even a short run of connected shots, flips the metric. **Is that still the same face? Is the lamp still where it was?**

Someone on r/aivideomaking laid out an approach at feature length: 56 characters, 87 locations, 115 props, a world built in a Metropolis mood. The comments argue tactics. The pain barely moves. **The hard part of an AI series is not generating. It is matching.**

## What the pain actually is

![Identity and set drift across cuts](../../assets/inline-ai-series-consistency-pain-01-en.jpg)

A short can ride luck: one still, then one extension. A series cannot. The same character has to survive a wide shot, a close-up, a turned back, and an emotional insert. The same room has to survive a reverse angle, day and night, and being on fire. The moment the model invents something, a new painting, a cereal box that moved, a mushy stranger in the wide, the audience leaves.

One comment said it cleanly:

> Treat continuity as structured spatial data. Go from the shot, to a 3D stage, to a physical lens, to a verified still, to video. Do not gamble with a text prompt.

That is the split from being good at prompting. A prompt buys one aesthetic hit. A series needs **identity and geography you can reuse across cuts.**

## The pipeline skeleton worth stealing

![Layered path from clay to video](../../assets/inline-ai-series-consistency-pain-02-en.jpg)

It is not one magic model. It is layered assets, fetched per shot.

1. **Story data is the spine.** Every shot encodes who is doing what, and what they feel. Expression libraries and framing emphasis grow from that.
2. **Character references, not one sheet for everything.** A wide shot leads with the full body: outfit, hair, build. A close-up leads with the face. An expression starts from a neutral headshot and describes the brows, the lids, the mouth, the jaw, and the gaze. Do not only write "sad."
3. **Locations as plates, not a re-description of the room.** Keep an establishing frame. Prompts lean on the action. Text drifts. Frames do not. Stronger still: index the camera solve against the plate, and crop to what that lens actually sees, so the model cannot invent from the whole room.
4. **3D clay, or a high-fidelity set, as a geometry lock.** A grey box invites the image model to redraw the set dressing every time. High-fidelity Blender, Gaussian splats, and hero props nail what must stay put. Several people found that an intermediate "cinematic" still invents background detail that then poisons the video pass. Sometimes an animatic, or the plate, straight to video holds better.
5. **Agents as a harness, not as the director.** One agent does the work. Another reviews it. Humans keep the creative calls. The original poster says consistency is the side that scales. What they watch for is whether **the emotion lands**. Consistent and dead still loses.

The scale in the post is the point. About 500 character references, 85 location states, 61 3D sets. A new story rebuilds the data and the assets. **What transfers is the workflow, not the Metropolis textures.**

## Field consensus from the thread

![Mushy wides and the per-shot triad](../../assets/inline-ai-series-consistency-pain-03-en.jpg)

- **A small face, a turned face, or a distant face loses the lock first.** Budget the re-renders there. Cut closer when the face must be readable. At a distance, people identify clothes and hair.
- **Each shot keeps three things: the reference, the seed, and the prompt.** When it is wrong, you know which line moved.
- **A crowd gets its own reference set**, defined once per scene: how many people, the formation, how they enter and leave. Do not reshuffle it every shot.
- **Lighting states are variants of the environment**: day, night, and fire. Do not hope the grey clay figures it out.
- **A mannequin owns the pose. A character sheet owns the morphology.** A full depth or Canny lock at 100% makes people look like the doll. Split the intent of the pose from the authority of the identity.

Moderators also hate posts that are just soup from a language model. The pipeline itself is still a real problem with real answers.

## My take

Shrink the biggest pain of AI series production to one line:

**Not resolution. Continuity of identity across shots. Not a stronger text-to-video model. Indexable assets for characters, rooms, and camera solves.**

Short form trained us to expect one surprise per generation. A series forces a different habit: engineer first, direct second. Make continuity something you can scale, then play genre and emotion in the previs. The original poster's bet is that keepers for a whole film can land under roughly a grand, if the system holds. The line from the thread that lasts is simpler. **You do not prompt your way into narrative length. You build spatial data, then you generate.**

## Related posts

- [[ai-era-clarity-matters|The scarcest skill in the AI era: saying things clearly]]
- [[selling-software-still-a-business-ai-vibe|Is selling software a fake problem now?]]
- [[software-not-valuable-ai-era|Is software worthless in the AI era?]]
- [[judge-dev-ability-in-ai-era|How to judge coding ability in the AI era]]
