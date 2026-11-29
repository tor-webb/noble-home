# Replacing the photos

The service and article pictures are currently original illustrations (`tools/illustrations.py`); the banner is
enlarged from the concept mockup. Re-running the illustration script overwrites any photos in those slots.
To use real photos instead, supply full-size images: **landscape, at least 1920 × 1080**.

Sources: your own photos (with written consent from anyone shown), licensed stock (for example Pexels or Unsplash,
check each licence), or an AI image generator. Never present stock or AI people as your staff or clients.

Add this to every AI prompt: *"photorealistic, natural window light, Kenyan home, dignified, sharp focus,
16:9, no text, no logos, no blood or open wounds"*.

| File name | What it should show |
|---|---|
| `hero` | A Kenyan nurse holding hands with a smiling older woman on a sofa; people on the right, space on the left |
| `post-delivery` | A mother holding her sleeping newborn at home |
| `post-surgery` | A nurse helping an adult resting comfortably at home after an operation |
| `wound-care` | Gloved hands applying a clean dressing to a forearm |
| `blood-pressure` | A nurse checking an older man's blood pressure with a digital monitor |
| `elderly-care` | A smiling older man at home |
| `colostomy` | A nurse calmly explaining care supplies to a seated adult |
| `injections` | Gloved hands preparing a syringe on a clean tray |
| `blood-sugar` | A finger-prick glucose test with a meter |
| `ng-feeding` | A nurse attending to an older patient with a feeding tube, resting upright in bed |
| `art-bp` | A blood pressure cuff and notebook on a table |
| `art-elderly` | An older adult and a family member smiling together |

## How to add them
Put the files in `photos/`, for example `photos/hero.jpg`, then run
`python3 tools/add_photos.py && python3 tools/build.py`, commit and push.
Or send them to your developer or assistant, named as above.
