# Make an AI Video Step by Step｜一步一步整 AI 片

Most AI video tools generate about 10 seconds at a time, cannot see your
reference clip, and drift on faces. Knowing the ceiling before you start
is the difference between a usable clip and an afternoon of retries.

## 0. State the ceiling first

Before generating anything, write down:

- Length per generation (usually ~10s) and how segments will join.
- Aspect ratio you will actually get (9:16, 16:9, or square).
- Whether the tool can see a reference image, a reference video, or
  neither. Most local tools see one still image plus your text — that is
  imitation, not frame-accurate recreation.
- Face lock: same face is a goal, not a guarantee. Plan to verify frames.

If the ceiling cannot do what you imagined, change the idea now, not
after five failed generations.

## 1. Lock the person first

1. Start from one clean reference image: same face, hair colour and
   length, light brows if that is the look, no microphone, no hair tie
   on the wrist unless it belongs in the scene.
2. Generate a still in the target outfit and scene. Approve the still —
   face, hair, outfit, background — before animating anything.
3. Only animate an approved still. Animating a wrong face just gives you
   a moving wrong face.

## 2. Write the prompt like a shot list

One clip, one action. Structure:

```text
[Same person as reference, same face, long straight vivid purple hair,
light brows] + [one action] + [scene] + [camera: static / slow push-in]
+ [lighting] + [aspect ratio, duration] + [music only, no voice]
```

- One action per clip: "walks toward camera and turns" is two clips.
- Say what must NOT move when it matters: "background completely static,
  camera does not move" for a parked-car or indoor shot.
- Keep identity sentences identical across every prompt in a series.
  Compress decoration, never compress identity.

## 3. Generate, then verify frames

- Extract frames (start, middle, end, and every join) and compare with
  the reference: face shape, hair colour and length, brow shade, hands,
  outfit details, background objects.
- Blue or neon light washes purple hair pale. If hair colour matters,
  choose warm or neutral light, or accept and flag the shift.
- A teeth-baring grin rounds the face; "closed-lip smile" keeps identity.
  "No makeup, flat light" makes the subject look tired — do not write it
  unless tired is the point.

## 4. Join segments honestly

- Separately generated segments reset pose. Joins will jump unless the
  end frame of one is the start frame of the next.
- Better: generate segment 2 from the last frame of segment 1.
- If a join still jumps, cut on movement or add a 4–6 frame dissolve.
  Never claim seamless when it is not — flag the join.

## 5. Finish like a real edit

- 720p keeps skin detail better than upscaling soft 480p. Generate at
  the highest clean resolution available; upscale after, if needed.
- Music only for short clips; add voice only when the clip is a spoken
  piece, and use your approved voice route, not a random TTS.
- Deliver one original-size file with a versioned name. Keep failed
  versions; do not delete them — you may need to compare or roll back.

## Checklist

- [ ] Ceiling stated before generating (length, ratio, reference, face)
- [ ] Still approved before animating
- [ ] One action per clip, identity sentences unchanged
- [ ] Frames checked: face, hair, brows, hands, background
- [ ] Joins checked and honestly flagged
- [ ] One original-size, version-named file delivered

---

Free tutorial from Akit — no paywall on the basics. More free tutorials, prompts and open-source skills: [linktr.ee/akitreads](https://linktr.ee/akitreads)
