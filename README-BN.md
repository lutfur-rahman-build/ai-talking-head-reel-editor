# Reel Expert Skills — FREE সংস্করণ (Kinetic Gold)

**একটাই স্টাইল, ফ্রি।** আপনার talking-head ভিডিও থেকে তৈরি হবে
**Kinetic Gold** স্টাইলের finished vertical reel: গোল্ড গ্রেডিয়েন্ট
hero word, Baloo Da 2 বাংলা ক্যাপশন, speaker-এর পেছনে text, motion-সহ
B-roll ছবি, 3D prop, map, sound effect আর music — শেষে ready-to-post
**1080x1920 MP4**।

Timeline-এ নিজে edit করতে হবে না। Pack-টা AI agent-কে দিন, plain
ভাষায় বলুন কী চান, preview still approve করুন, finished MP4 নিন।

## কীভাবে শুরু করবেন

1. Pack unzip করে folder structure যেমন আছে তেমন রাখুন।
2. AI agent খুলুন (Claude Code / code execution-সহ Claude app / shell
   চালাতে পারে এমন agent)।
3. Agent-কে বলুন: **"এই ফোল্ডারের SKILL.md পড়ে follow করো। আমার
   ভিডিও: my-video.mp4"**
4. Agent শুরুতেই একবারে সব প্রশ্ন করবে — B-roll/product asset আছে
   কিনা তাও। না থাকলে caption-এর সাথে মিলিয়ে AI নিজে ছবি বানিয়ে
   slow zoom/pan motion দিয়ে বসাবে।
5. Preview still approve করে finished MP4 নিন।

## যা যা লাগবে

- Windows/Mac কম্পিউটার (শুধু ফোনে চলবে না)
- Python 3.9+ আর ffmpeg (`docs/setup-windows.md` / `docs/setup-mac.md`)
- প্রথমবার ইন্টারনেট + প্রায় ১ GB ডাউনলোড; render নিজের কম্পিউটারেই
  হয়, কয়েক মিনিট লাগে

## সৎভাবে কিছু সীমাবদ্ধতা

- বাংলা speech recognition ভুল করতে পারে; `fix.txt` দিয়ে ঠিক করা
  যায়। Post করার আগে নাম/দাম/নম্বর check করুন।
- ক্যাপশন hero-word স্টাইলের, হুবহু subtitle নয়।
- মাথার পেছনে text-এর জন্য filming-এর সময় মাথার উপরে/চারপাশে
  জায়গা রাখুন।
- Graphic beat-এ সবসময় ছবি থাকবে (text-এর পেছনে full
  background/crop ছবি, অথবা text line-এর মাঝে product/icon ছবি) —
  flat text-only scene কখনো নয়।
- দাম, ফোন, discount বা claim AI কখনো বানাবে না; ওগুলো আপনাকেই
  দিতে হবে।

## লাইসেন্স (সংক্ষেপে)

- ব্যক্তিগত কনটেন্টের জন্য ফ্রি (নিজের ও client-এর ভিডিও)। তৈরি
  ভিডিও বাণিজ্যিকভাবে ব্যবহার করা যাবে।
- **এই pack কপি করে বিক্রি, resell, repackage বা re-upload করা
  নিষেধ।** কেউ চাইলে original creator-এর post-এ পাঠান।
- Third-party licence text ও legal notice `licenses/` ফোল্ডারে আছে;
  প্রতিটি copy-তে অক্ষত রাখুন।

সমস্যা হলে আগে `docs/troubleshooting.md` আর `docs/FAQ.md` দেখুন।

<!-- built-by: github.com/lutfur-rahman-build | free-final | fp:acb0d351b895cc79 -->
