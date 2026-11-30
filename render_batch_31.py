import sys, os, time, shutil
from pathlib import Path

STUDIO_DIR = Path(r"C:\Users\DELL\Downloads\MultiBrowser_Studio_v1_3_extended_source1")
ROOT_DIR = STUDIO_DIR / "multibrowser_mvp"
sys.path.insert(0, str(ROOT_DIR))

from addons.vertical_video_renderer import VerticalVideoRenderer

DESKTOP_DIR = Path(r"C:\Users\DELL\Desktop\Batch_31_Ca_Khuya_23H_19_Reels")
STUDIO_PACKAGE_DIR = ROOT_DIR / "reels_packages" / "Batch_31_Ca_Khuya_23H_19_Reels"
DOWNLOADS_DIR = ROOT_DIR / "data" / "reels_pipeline_workspace" / "downloads"

DESKTOP_DIR.mkdir(parents=True, exist_ok=True)
STUDIO_PACKAGE_DIR.mkdir(parents=True, exist_ok=True)

pratt_src = str(DOWNLOADS_DIR / "chris_pratt_graham_card_trick.mp4")
emma_src = str(DOWNLOADS_DIR / "emma_stone_fallon_lipsync.mp4")

# 1. Write the full posting instructions text file
guide_content = """================================================================================
   BỘ NỘI DUNG ĐĂNG TẢI 19 REELS FACEBOOK - CA KHUYA 23:00 (BATCH 31)
   Chủ đề: 2 Siêu Phẩm Triệu View (Chris Pratt Card Trick & Emma Stone Lip Sync)
   Website đích: CurioVault (watch.curiovault.site & curiovault.site)
   Thời gian tạo: 30/11/2026 23:00:00
================================================================================

QUY TRÌNH ĐĂNG 2 BƯỚC ĐẠT TRIỆU VIEW & KHÔNG BỊ BÓP REACH:
▶ BƯỚC 1: ĐĂNG VIDEO + DÁN CAPTION (KHÔNG ĐỂ LINK TRONG CAPTION)
   - Chọn file video Reels tương ứng trong thư mục Batch_31_Ca_Khuya_23H_19_Reels.
   - Dán toàn bộ CAPTION (chứa Hook giật gân + Hashtags). Bấm Đăng ngay.

▶ BƯỚC 2: GẮN BÌNH LUẬN ĐẦU TIÊN & GHIM (FIRST COMMENT WITH PINNED LINK)
   - Vào mục bình luận của video vừa đăng, dán FIRST COMMENT (chứa link Gateway).
   - Bấm nút 3 chấm bên cạnh bình luận -> Chọn 'Ghim bình luận' (Pin comment).
================================================================================

--------------------------------------------------------------------------------
PHẦN 1: 9 FANPAGE CỦA CÁC ACC CŨ (Profile 126, 107, 125)
Chủ đề: Chris Pratt 'Failed' Card Trick on Graham Norton (BBC Miracle)
Link Gateway: https://watch.curiovault.site/go/pratt
--------------------------------------------------------------------------------

PAGE #01 / 19: [The Late Night Vault] (Profile 126)
  • Page ID: 61596275087012
  • Link Page: https://www.facebook.com/profile.php?id=61596275087012
  • Video: #B31_C01.mp4 (Desktop\\Batch_31_Ca_Khuya_23H_19_Reels\\#B31_C01.mp4)
  • Link Gateway: https://watch.curiovault.site/go/pratt

--- [BƯỚC 1: CAPTION ĐĂNG BÀI - COPY TOÀN BỘ ĐOẠN DƯỚI] ---
Chris Pratt attempting a complex card trick in front of Graham Norton and will.i.am! 😂 You could feel the pure skepticism in the room! Full uncut magic trick in comments! #ChrisPratt #GrahamNorton #WilliAm #MagicTrick #BBC #TalkShowBites #ViralReels #FunnyCelebrity

--- [BƯỚC 2: BÌNH LUẬN ĐẦU TIÊN & GHIM (FIRST COMMENT)] ---
He hadn't practiced this trick in ten years and chose British TV to try it 😂 Watch the full uncut 6-minute miracle here: https://watch.curiovault.site/go/pratt

--------------------------------------------------------------------------------

PAGE #02 / 19: [Celeb Hot Seat] (Profile 107)
  • Page ID: 61596512796868
  • Link Page: https://www.facebook.com/profile.php?id=61596512796868
  • Video: #B31_C02.mp4 (Desktop\\Batch_31_Ca_Khuya_23H_19_Reels\\#B31_C02.mp4)
  • Link Gateway: https://watch.curiovault.site/go/pratt

--- [BƯỚC 1: CAPTION ĐĂNG BÀI - COPY TOÀN BỘ ĐOẠN DƯỚI] ---
Chris Pratt asking will.i.am to secretly pick a card and sign it! 🃏 The confidence before the absolute trainwreck was priceless! Full breakdown in comments! #ChrisPratt #TheGrahamNortonShow #CardTrick #CelebInterviews #HollywoodMoments #ViralVideo

--- [BƯỚC 2: BÌNH LUẬN ĐẦU TIÊN & GHIM (FIRST COMMENT)] ---
will.i.am's facial expressions during this entire routine were pure gold 😭 Catch the full uncut video breakdown here: https://watch.curiovault.site/go/pratt

--------------------------------------------------------------------------------

PAGE #03 / 19: [Talkshow Bites Highlights] (Profile 125)
  • Page ID: 61596894920147
  • Link Page: https://www.facebook.com/profile.php?id=61596894920147
  • Video: #B31_C03.mp4 (Desktop\\Batch_31_Ca_Khuya_23H_19_Reels\\#B31_C03.mp4)
  • Link Gateway: https://watch.curiovault.site/go/pratt

--- [BƯỚC 1: CAPTION ĐĂNG BÀI - COPY TOÀN BỘ ĐOẠN DƯỚI] ---
'I haven't done this trick in ten years...' 😂 Chris Pratt fumbling the cards while Graham Norton roasts him on live TV! Full hilarious clip in comments! #ChrisPratt #GrahamNortonShow #BBCOne #MagicFail #FunnyTalkShow #BritishHumor #ReelsViral

--- [BƯỚC 2: BÌNH LUẬN ĐẦU TIÊN & GHIM (FIRST COMMENT)] ---
Fumbling the shuffle in front of millions of BBC viewers 😂 Watch the full uncut story here: https://watch.curiovault.site/go/pratt

--------------------------------------------------------------------------------

PAGE #04 / 19: [The Famous Interview] (Profile 126)
  • Page ID: 61596489387431
  • Link Page: https://www.facebook.com/profile.php?id=61596489387431
  • Video: #B31_C04.mp4 (Desktop\\Batch_31_Ca_Khuya_23H_19_Reels\\#B31_C04.mp4)
  • Link Gateway: https://watch.curiovault.site/go/pratt

--- [BƯỚC 1: CAPTION ĐĂNG BÀI - COPY TOÀN BỘ ĐOẠN DƯỚI] ---
The exact second the card trick failed and the whole couch fell silent! 💀 will.i.am's deep sigh was soul-crushing! Full classic scene in comments! #ChrisPratt #FailArmy #AwkwardMoments #GrahamNorton #TalkShowFails #LiveTelevision #ViralReels

--- [BƯỚC 2: BÌNH LUẬN ĐẦU TIÊN & GHIM (FIRST COMMENT)] ---
When you claim to be a magician and pull out the completely wrong card 😂 Watch what happened next here: https://watch.curiovault.site/go/pratt

--------------------------------------------------------------------------------

PAGE #05 / 19: [Famous Faces Live] (Profile 107)
  • Page ID: 61596637845348
  • Link Page: https://www.facebook.com/profile.php?id=61596637845348
  • Video: #B31_C05.mp4 (Desktop\\Batch_31_Ca_Khuya_23H_19_Reels\\#B31_C05.mp4)
  • Link Gateway: https://watch.curiovault.site/go/pratt

--- [BƯỚC 1: CAPTION ĐĂNG BÀI - COPY TOÀN BỘ ĐOẠN DƯỚI] ---
Look at Chris Pratt visibly sweating under the studio lights as Graham Norton relentlessly mocks him! 🤣 Full awkward brilliance in comments! #ChrisPratt #GrahamNortonShow #AwkwardInterviews #RoastMode #FunnyActors #ReelsViral

--- [BƯỚC 2: BÌNH LUẬN ĐẦU TIÊN & GHIM (FIRST COMMENT)] ---
Graham Norton never misses an opportunity to roast a Hollywood A-lister 😂 Catch the full uncut scene here: https://watch.curiovault.site/go/pratt

--------------------------------------------------------------------------------

PAGE #06 / 19: [Star Chat Central] (Profile 125)
  • Page ID: 61596499808388
  • Link Page: https://www.facebook.com/profile.php?id=61596499808388
  • Video: #B31_C06.mp4 (Desktop\\Batch_31_Ca_Khuya_23H_19_Reels\\#B31_C06.mp4)
  • Link Gateway: https://watch.curiovault.site/go/pratt

--- [BƯỚC 1: CAPTION ĐĂNG BÀI - COPY TOÀN BỘ ĐOẠN DƯỚI] ---
'Wait, wait! Give me one more second to fix this!' 🃏 Chris Pratt scrambling through the cards in pure desperation! Full clip in comments! #ChrisPratt #MagicRoutine #Desperation #GrahamNorton #FunnyMoments #MustWatch #Viral

--- [BƯỚC 2: BÌNH LUẬN ĐẦU TIÊN & GHIM (FIRST COMMENT)] ---
Everyone thought he was done for... and then this happened 😂 Watch the full uncut 6-minute video here: https://watch.curiovault.site/go/pratt

--------------------------------------------------------------------------------

PAGE #07 / 19: [Hollywood Laughs Daily] (Profile 107)
  • Page ID: 61596488732959
  • Link Page: https://www.facebook.com/profile.php?id=61596488732959
  • Video: #B31_C07.mp4 (Desktop\\Batch_31_Ca_Khuya_23H_19_Reels\\#B31_C07.mp4)
  • Link Gateway: https://watch.curiovault.site/go/pratt

--- [BƯỚC 1: CAPTION ĐĂNG BÀI - COPY TOÀN BỘ ĐOẠN DƯỚI] ---
THE IMPOSSIBLE MIRACLE! 😱 Chris Pratt actually pulls out will.i.am's exact signed card! Nobody saw this coming! Full standing ovation in comments! #ChrisPratt #MindBlown #CardTrickMiracle #GrahamNorton #WilliAm #MagicTricks #ReelsViral

--- [BƯỚC 2: BÌNH LUẬN ĐẦU TIÊN & GHIM (FIRST COMMENT)] ---
Even professional magicians couldn't explain how he pulled this off on the spot 😭 Watch the full uncut moment here: https://watch.curiovault.site/go/pratt

--------------------------------------------------------------------------------

PAGE #08 / 19: [The Red Couch Uncut] (Profile 126)
  • Page ID: 61596841170701
  • Link Page: https://www.facebook.com/profile.php?id=61596841170701
  • Video: #B31_C08.mp4 (Desktop\\Batch_31_Ca_Khuya_23H_19_Reels\\#B31_C08.mp4)
  • Link Gateway: https://watch.curiovault.site/go/pratt

--- [BƯỚC 1: CAPTION ĐĂNG BÀI - COPY TOÀN BỘ ĐOẠN DƯỚI] ---
will.i.am literally jumping off the red couch in total disbelief! 🔥 The entire BBC studio exploded! Full epic moment in comments! #GrahamNorton #WilliAmReaction #ChrisPrattMagic #BritishTV #TalkShowMoments #EpicReels #Viral

--- [BƯỚC 2: BÌNH LUẬN ĐẦU TIÊN & GHIM (FIRST COMMENT)] ---
will.i.am lost his mind on live television 😂 Watch the full uncut 6-minute standing ovation here: https://watch.curiovault.site/go/pratt

--------------------------------------------------------------------------------

PAGE #09 / 19: [Viral Show Bites] (Profile 125)
  • Page ID: 61596602334800
  • Link Page: https://www.facebook.com/profile.php?id=61596602334800
  • Video: #B31_C09.mp4 (Desktop\\Batch_31_Ca_Khuya_23H_19_Reels\\#B31_C09.mp4)
  • Link Gateway: https://watch.curiovault.site/go/pratt

--- [BƯỚC 1: CAPTION ĐĂNG BÀI - COPY TOÀN BỘ ĐOẠN DƯỚI] ---
Chris Pratt's triumphant victory lap after rescuing the most disastrous card trick ever attempted! 😂 Pure charisma! Full story in comments! #ChrisPratt #VictoryLap #GrahamNortonShow #StarLord #HollywoodCharisma #ViralReels

--- [BƯỚC 2: BÌNH LUẬN ĐẦU TIÊN & GHIM (FIRST COMMENT)] ---
From total humiliation to legendary triumph in 30 seconds 😂 Catch the full uncut video breakdown here: https://watch.curiovault.site/go/pratt

--------------------------------------------------------------------------------
PHẦN 2: 10 FANPAGE CỦA PROFILE 3 (Profile 153)
--------------------------------------------------------------------------------

PAGE #10 / 19: [Ava Johnson] (Profile 153)
  • Page ID: 61596876214683
  • Link Page: https://www.facebook.com/profile.php?id=61596876214683
  • Video: #B31_C10.mp4 (Desktop\\Batch_31_Ca_Khuya_23H_19_Reels\\#B31_C10.mp4)
  • Link Gateway: https://watch.curiovault.site/go/pratt

--- [BƯỚC 1: CAPTION ĐĂNG BÀI - COPY TOÀN BỘ ĐOẠN DƯỚI] ---
Why 40+ million people still rewatch Chris Pratt's legendary BBC card trick ten years later! 🔥 Pure entertainment gold! Full clip in comments! #ChrisPratt #TheGrahamNortonShow #BBCMagic #ViralMoments #MustWatch #TelevisionLegends

--- [BƯỚC 2: BÌNH LUẬN ĐẦU TIÊN & GHIM (FIRST COMMENT)] ---
The single greatest talk show magic trick ever broadcasted on television 🔥 Watch the full uncut 6-minute video here: https://watch.curiovault.site/go/pratt

--------------------------------------------------------------------------------

PAGE #11 / 19: [Hannah White] (Profile 153)
  • Page ID: 61597088725563
  • Link Page: https://www.facebook.com/profile.php?id=61597088725563
  • Video: #B31_C11.mp4 (Desktop\\Batch_31_Ca_Khuya_23H_19_Reels\\#B31_C11.mp4)
  • Link Gateway: https://watch.curiovault.site/go/emmastone

--- [BƯỚC 1: CAPTION ĐĂNG BÀI - COPY TOÀN BỘ ĐOẠN DƯỚI] ---
The night Emma Stone stepped onto The Tonight Show and changed Lip Sync Battles forever! 🔥 Jimmy Fallon had no idea what was coming! Full battle in comments! #EmmaStone #JimmyFallon #LipSyncBattle #TonightShow #ViralTelevision #EpicMoments #PopCulture

--- [BƯỚC 2: BÌNH LUẬN ĐẦU TIÊN & GHIM (FIRST COMMENT)] ---
Over 120 million people watched Emma Stone completely dismantle Jimmy Fallon 🔥 Catch the full uncut battle here: https://watch.curiovault.site/go/emmastone

--------------------------------------------------------------------------------

PAGE #12 / 19: [Amelia Smith] (Profile 153)
  • Page ID: 61597182591278
  • Link Page: https://www.facebook.com/profile.php?id=61597182591278
  • Video: #B31_C12.mp4 (Desktop\\Batch_31_Ca_Khuya_23H_19_Reels\\#B31_C12.mp4)
  • Link Gateway: https://watch.curiovault.site/go/emmastone

--- [BƯỚC 1: CAPTION ĐĂNG BÀI - COPY TOÀN BỘ ĐOẠN DƯỚI] ---
Jimmy Fallon thought his first song was strong, but Emma Stone was just warming up! 😂 Her game face was intense! Full uncut battle in comments! #EmmaStone #FallonTonight #LipSyncWar #ComedyLegends #TonightShowMoments #ViralReels

--- [BƯỚC 2: BÌNH LUẬN ĐẦU TIÊN & GHIM (FIRST COMMENT)] ---
Fallon really thought he had a chance until she took the microphone 😭 Watch the full uncut 7-minute battle here: https://watch.curiovault.site/go/emmastone

--------------------------------------------------------------------------------

PAGE #13 / 19: [Sophia Miller] (Profile 153)
  • Page ID: 61597120314096
  • Link Page: https://www.facebook.com/profile.php?id=61597120314096
  • Video: #B31_C13.mp4 (Desktop\\Batch_31_Ca_Khuya_23H_19_Reels\\#B31_C13.mp4)
  • Link Gateway: https://watch.curiovault.site/go/emmastone

--- [BƯỚC 1: CAPTION ĐĂNG BÀI - COPY TOÀN BỘ ĐOẠN DƯỚI] ---
Emma Stone performing Blues Traveler's 'Hook' with flawless harmonica mime! 🎷 Look at her lips matching every single note! Full video in comments! #EmmaStone #BluesTraveler #HookSong #HarmonicaMime #LipSyncPerfection #NBCFallon #Viral

--- [BƯỚC 2: BÌNH LUẬN ĐẦU TIÊN & GHIM (FIRST COMMENT)] ---
The harmonica solo lip sync is a technical acting masterclass 😂 Watch the full uncut clip here: https://watch.curiovault.site/go/emmastone

--------------------------------------------------------------------------------

PAGE #14 / 19: [Ella Thompson] (Profile 153)
  • Page ID: 61597090884193
  • Link Page: https://www.facebook.com/profile.php?id=61597090884193
  • Video: #B31_C14.mp4 (Desktop\\Batch_31_Ca_Khuya_23H_19_Reels\\#B31_C14.mp4)
  • Link Gateway: https://watch.curiovault.site/go/emmastone

--- [BƯỚC 1: CAPTION ĐĂNG BÀI - COPY TOÀN BỘ ĐOẠN DƯỚI] ---
Her intense facial commitment during the chorus had Jimmy Fallon clutching his chest! 🤣 Emma Stone does NOT play around! Full battle in comments! #EmmaStone #LipSyncShowdown #TonightShowNBC #JimmyFallonShow #HilariousMoments #ViralVideo

--- [BƯỚC 2: BÌNH LUẬN ĐẦU TIÊN & GHIM (FIRST COMMENT)] ---
She gave 150% energy on every single syllable 😂 Full uncut video breakdown here: https://watch.curiovault.site/go/emmastone

--------------------------------------------------------------------------------

PAGE #15 / 19: [Lily Davis] (Profile 153)
  • Page ID: 61596966810808
  • Link Page: https://www.facebook.com/profile.php?id=61596966810808
  • Video: #B31_C15.mp4 (Desktop\\Batch_31_Ca_Khuya_23H_19_Reels\\#B31_C15.mp4)
  • Link Gateway: https://watch.curiovault.site/go/emmastone

--- [BƯỚC 1: CAPTION ĐĂNG BÀI - COPY TOÀN BỘ ĐOẠN DƯỚI] ---
The moment Emma Stone selected Ludacris's 'All I Do Is Win' for the grand finale! 💀 Fallon's jaw literally hit the floor! Full battle in comments! #EmmaStone #Ludacris #AllIDoIsWin #HipHopReels #TonightShowFallon #EpicLipSync #Trending

--- [BƯỚC 2: BÌNH LUẬN ĐẦU TIÊN & GHIM (FIRST COMMENT)] ---
Fallon realized right then and there he was about to get smoked 😭 Watch the full uncut 7-minute performance here: https://watch.curiovault.site/go/emmastone

--------------------------------------------------------------------------------

PAGE #16 / 19: [Chloe Martin] (Profile 153)
  • Page ID: 61596887164223
  • Link Page: https://www.facebook.com/profile.php?id=61596887164223
  • Video: #B31_C16.mp4 (Desktop\\Batch_31_Ca_Khuya_23H_19_Reels\\#B31_C16.mp4)
  • Link Gateway: https://watch.curiovault.site/go/emmastone

--- [BƯỚC 1: CAPTION ĐĂNG BÀI - COPY TOÀN BỘ ĐOẠN DƯỚI] ---
Emma Stone rapping Ludacris at 200 miles per hour without missing a single syllable! 🔥 The fastest mouth in Hollywood! Full performance in comments! #EmmaStone #FastRap #LudacrisVerse #SpeedRap #TonightShowViral #FemaleRappers #ReelsViral

--- [BƯỚC 2: BÌNH LUẬN ĐẦU TIÊN & GHIM (FIRST COMMENT)] ---
Even Ludacris himself praised her lightning-fast diction 🔥 Catch the full uncut scene here: https://watch.curiovault.site/go/emmastone

--------------------------------------------------------------------------------

PAGE #17 / 19: [Charlotte Wilson] (Profile 153)
  • Page ID: 61596756939819
  • Link Page: https://www.facebook.com/profile.php?id=61596756939819
  • Video: #B31_C17.mp4 (Desktop\\Batch_31_Ca_Khuya_23H_19_Reels\\#B31_C17.mp4)
  • Link Gateway: https://watch.curiovault.site/go/emmastone

--- [BƯỚC 1: CAPTION ĐĂNG BÀI - COPY TOÀN BỘ ĐOẠN DƯỚI] ---
Dropping to her knees with pure rockstar energy! 🎸 Questlove and The Roots were going absolutely wild! Full epic battle in comments! #EmmaStone #TheRoots #Questlove #RockstarEnergy #TonightShowStudio #LiveMusicHumor #ViralReels

--- [BƯỚC 2: BÌNH LUẬN ĐẦU TIÊN & GHIM (FIRST COMMENT)] ---
The whole 30 Rock studio was standing on their feet cheering 😭 Watch the full uncut video here: https://watch.curiovault.site/go/emmastone

--------------------------------------------------------------------------------

PAGE #18 / 19: [Emily Thomas] (Profile 153)
  • Page ID: 61596728021062
  • Link Page: https://www.facebook.com/profile.php?id=61596728021062
  • Video: #B31_C18.mp4 (Desktop\\Batch_31_Ca_Khuya_23H_19_Reels\\#B31_C18.mp4)
  • Link Gateway: https://watch.curiovault.site/go/emmastone

--- [BƯỚC 1: CAPTION ĐĂNG BÀI - COPY TOÀN BỘ ĐOẠN DƯỚI] ---
Jimmy Fallon literally bowing down to Emma Stone in complete, humble defeat! 😂 'I am not worthy!' Full legendary battle in comments! #EmmaStone #JimmyFallonDefeat #LipSyncChampion #TonightShowNBC #ComedyRoyalty #ViralMoments

--- [BƯỚC 2: BÌNH LUẬN ĐẦU TIÊN & GHIM (FIRST COMMENT)] ---
Fallon completely surrendered on his own show 😂 Watch the full uncut 7-minute battle here: https://watch.curiovault.site/go/emmastone

--------------------------------------------------------------------------------

PAGE #19 / 19: [Grace Moore] (Profile 153)
  • Page ID: 61596601786847
  • Link Page: https://www.facebook.com/profile.php?id=61596601786847
  • Video: #B31_C19.mp4 (Desktop\\Batch_31_Ca_Khuya_23H_19_Reels\\#B31_C19.mp4)
  • Link Gateway: https://watch.curiovault.site/go/emmastone

--- [BƯỚC 1: CAPTION ĐĂNG BÀI - COPY TOÀN BỘ ĐOẠN DƯỚI] ---
Why Emma Stone's Lip Sync Battle remains the most legendary 7 minutes in late-night television history! 🔥 120M+ views! Full uncut breakdown in comments! #EmmaStone #LateNightLegend #TonightShowHit #PopCultureHistory #ViralSensations #MustWatch

--- [BƯỚC 2: BÌNH LUẬN ĐẦU TIÊN & GHIM (FIRST COMMENT)] ---
The video that launched a thousand lip sync battles across the world 🔥 Watch the full uncut 7-minute performance here: https://watch.curiovault.site/go/emmastone

================================================================================
"""

guide_desktop = DESKTOP_DIR / "HUONG_DAN_DANG_19_REELS_CA_KHUYA.txt"
with open(guide_desktop, "w", encoding="utf-8") as f:
    f.write(guide_content)

guide_brain = Path(r"C:\Users\DELL\.gemini\antigravity\brain\b825c672-30da-4ae2-83c0-e38c8e2a482d\HUONG_DAN_DANG_19_REELS_CA_KHUYA.txt")
with open(guide_brain, "w", encoding="utf-8") as f:
    f.write(guide_content)

print("Saved guide text file!")

# 2. Render tasks
renderer = VerticalVideoRenderer()

tasks = [
    # Chris Pratt Graham Norton Card Trick (10 clips)
    {"code": "#B31_C01", "src": pratt_src, "start": 15.0, "end": 45.0, "top": "CHRIS PRATT ATTEMPTS A MAGIC TRICK ON THE BBC", "bot": "GRAHAM NORTON AND WILL.I.AM WATCHING IN SKEPTICISM"},
    {"code": "#B31_C02", "src": pratt_src, "start": 45.0, "end": 75.0, "top": "ASKING WILL.I.AM TO PICK AND SIGN A SECRET CARD", "bot": "THE CONFIDENT HOLLYWOOD STAR BEFORE THE DISASTER"},
    {"code": "#B31_C03", "src": pratt_src, "start": 75.0, "end": 105.0, "top": "CHRIS PRATT SHUFFLING THE DECK WITH ZERO TECHNIQUE", "bot": "'I HAVEN'T PRACTICED THIS TRICK IN OVER TEN YEARS'"},
    {"code": "#B31_C04", "src": pratt_src, "start": 105.0, "end": 135.0, "top": "THE FIRST REVEAL FAILS HORRIBLY ON LIVE TELEVISION", "bot": "WILL.I.AM'S DISAPPOINTED SIGH BREAKS THE STUDIO"},
    {"code": "#B31_C05", "src": pratt_src, "start": 135.0, "end": 165.0, "top": "CHRIS PRATT SWEATING AS THE TRICK FALLS APART", "bot": "GRAHAM NORTON MOCKING HIS FAILED MAGICIAN DREAMS"},
    {"code": "#B31_C06", "src": pratt_src, "start": 165.0, "end": 195.0, "top": "'WAIT GIVE ME ONE MORE CHANCE TO FIX THIS'", "bot": "SCRAMBLING THROUGH THE CARDS IN PURE DESPERATION"},
    {"code": "#B31_C07", "src": pratt_src, "start": 195.0, "end": 225.0, "top": "THE EXACT SECOND THE IMPOSSIBLE MIRACLE HAPPENED", "bot": "PULLING OUT WILL.I.AM'S EXACT SIGNED CARD FROM THE DECK"},
    {"code": "#B31_C08", "src": pratt_src, "start": 225.0, "end": 255.0, "top": "WILL.I.AM JUMPING OFF THE SOFA IN TOTAL DISBELIEF", "bot": "THE ENTIRE BBC AUDIENCE ERUPTING IN A STANDING OVATION"},
    {"code": "#B31_C09", "src": pratt_src, "start": 255.0, "end": 285.0, "top": "CHRIS PRATT'S TRIUMPHANT VICTORY LAP ON STAGE", "bot": "HOW A FAILED CARD TRICK TURNED INTO A LEGEND"},
    {"code": "#B31_C10", "src": pratt_src, "start": 285.0, "end": 315.0, "top": "EVEN GRAHAM NORTON COULD NOT BELIEVE HIS EYES", "bot": "OVER 40 MILLION VIEWS ON BRITISH TELEVISION HISTORY"},

    # Emma Stone Jimmy Fallon Lip Sync (9 clips)
    {"code": "#B31_C11", "src": emma_src, "start": 20.0, "end": 50.0, "top": "EMMA STONE CHALLENGES JIMMY FALLON TO LIP SYNC", "bot": "THE BATTLE THAT CREATED A GLOBAL TELEVISION PHENOMENON"},
    {"code": "#B31_C12", "src": emma_src, "start": 50.0, "end": 80.0, "top": "JIMMY FALLON THOUGHT HE WAS SAFE WITH HIS FIRST SONG", "bot": "UNPOPULAR OPINION: FALLON NEVER HAD A CHANCE TONIGHT"},
    {"code": "#B31_C13", "src": emma_src, "start": 80.0, "end": 110.0, "top": "EMMA STONE TAKES THE MIC WITH BLUES TRAVELER", "bot": "FLAWLESS HARMONICA LIP SYNC SHOCKED THE AUDIENCE"},
    {"code": "#B31_C14", "src": emma_src, "start": 110.0, "end": 140.0, "top": "HER INTENSE FACIAL COMMITMENT DURING THE CHORUS", "bot": "JIMMY FALLON WATCHING FROM THE SIDE IN AWE"},
    {"code": "#B31_C15", "src": emma_src, "start": 140.0, "end": 170.0, "top": "THE FINALE: EMMA PICKS LUDACRIS 'ALL I DO IS WIN'", "bot": "FALLON'S JAW LITERALLY DROPPED TO THE FLOOR"},
    {"code": "#B31_C16", "src": emma_src, "start": 170.0, "end": 200.0, "top": "DELIVERING LUDACRIS RAP AT LIGHTNING BULLET SPEED", "bot": "EVERY SINGLE SYLLABLE MATCHED WITH PURE PERFECTION"},
    {"code": "#B31_C17", "src": emma_src, "start": 200.0, "end": 230.0, "top": "DROPPING TO HER KNEES WITH RELENTLESS ENERGY", "bot": "THE ROOTS BAND AND STUDIO AUDIENCE GOING HYSTERICAL"},
    {"code": "#B31_C18", "src": emma_src, "start": 230.0, "end": 260.0, "top": "JIMMY FALLON BOWING DOWN IN COMPLETE DEFEAT", "bot": "'I WAS NOT PREPARED FOR THAT LEVEL OF GREATNESS'"},
    {"code": "#B31_C19", "src": emma_src, "start": 260.0, "end": 290.0, "top": "OVER 120 MILLION VIEWS ACROSS ALL SOCIAL PLATFORMS", "bot": "CROWNED THE GREATEST LIP SYNC BATTLE IN TV HISTORY"}
]

total = len(tasks)
print(f"Starting rendering Batch 31: {total} clips...")

for idx, t in enumerate(tasks, start=1):
    code = t["code"]
    desktop_file = DESKTOP_DIR / f"{code}.mp4"
    package_file = STUDIO_PACKAGE_DIR / f"{code}.mp4"
    
    if desktop_file.exists() and desktop_file.stat().st_size > 1000000:
        if not package_file.exists():
            shutil.copy2(desktop_file, package_file)
        print(f"[{idx}/{total}] {code} already exists ({desktop_file.stat().st_size / 1024 / 1024:.2f} MB), skipped render.")
        continue
        
    t0 = time.time()
    res = renderer.render_reel(
        source_video=t["src"],
        start_sec=t["start"],
        end_sec=t["end"],
        top_hook=t["top"],
        bottom_hook=t["bot"],
        output_path=str(desktop_file),
        watermark_text="CurioVault.site"
    )
    shutil.copy2(desktop_file, package_file)
    dur = time.time() - t0
    size_mb = desktop_file.stat().st_size / 1024 / 1024
    print(f"[{idx}/{total}] Rendered {code} in {dur:.1f}s ({size_mb:.2f} MB)")

print("=== ALL 19 CLIPS RENDERED AND SYNCED SUCCESSFULLY FOR BATCH 31! ===")
