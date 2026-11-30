import sys, os, time, shutil
from pathlib import Path

STUDIO_DIR = Path(r"C:\Users\DELL\Downloads\MultiBrowser_Studio_v1_3_extended_source1")
ROOT_DIR = STUDIO_DIR / "multibrowser_mvp"
sys.path.insert(0, str(ROOT_DIR))

from addons.vertical_video_renderer import VerticalVideoRenderer

DESKTOP_DIR = Path(r"C:\Users\DELL\Desktop\Batch_31_Ca_Khuya_23H_19_Reels")
STUDIO_PACKAGE_DIR = ROOT_DIR / "reels_packages" / "Batch_31_Ca_Khuya_23H_19_Reels"

DESKTOP_DIR.mkdir(parents=True, exist_ok=True)
STUDIO_PACKAGE_DIR.mkdir(parents=True, exist_ok=True)

quiz_src = str(Path(r"D:\tạo web miễn phí hosting\temp_videos\friends_quiz.mp4.webm"))
break_src = str(Path(r"D:\tạo web miễn phí hosting\temp_videos\friends_break.mp4.webm"))

# 1. Write the full posting instructions text file
guide_content = """================================================================================
   BỘ NỘI DUNG ĐĂNG TẢI 19 REELS FACEBOOK - CA KHUYA 23:00 (BATCH 31)
   Chủ đề: FRIENDS SITCOM SERIES (The Ultimate Apartment Quiz & 'We Were On A Break!')
   Website đích: CurioVault (watch.curiovault.site & curiovault.site)
   Thời gian tạo: 30/11/2026 23:00:00
================================================================================

QUY TRÌNH ĐĂNG 2 BƯỚC ĐẠT TRIỆU VIEW & KHÔNG BỊ BÓP REACH:
▶ BƯỚC 1: ĐĂNG VIDEO + DÁN CAPTION (KHÔNG ĐỂ LINK TRONG CAPTION)
   - Chọn file video Reels tương ứng trong thư mục Desktop\\Batch_31_Ca_Khuya_23H_19_Reels.
   - Dán toàn bộ CAPTION (chứa Hook giật gân + Hashtags). Bấm Đăng ngay.

▶ BƯỚC 2: GẮN BÌNH LUẬN ĐẦU TIÊN & GHIM (FIRST COMMENT WITH PINNED LINK)
   - Vào mục bình luận của video vừa đăng, dán FIRST COMMENT (chứa link Gateway).
   - Bấm nút 3 chấm bên cạnh bình luận -> Chọn 'Ghim bình luận' (Pin comment).
================================================================================

--------------------------------------------------------------------------------
PHẦN 1: 9 FANPAGE CỦA CÁC ACC CŨ (Profile 126, 107, 125)
Chủ đề: The Ultimate Friends Apartment Quiz ("Miss Chanandler Bong" & "Transponster")
Link Gateway: https://watch.curiovault.site/go/quiz
--------------------------------------------------------------------------------

PAGE #01 / 19: [The Late Night Vault] (Profile 126)
  • Page ID: 61596275087012
  • Link Page: https://www.facebook.com/profile.php?id=61596275087012
  • Video: #B31_C01.mp4 (Desktop\\Batch_31_Ca_Khuya_23H_19_Reels\\#B31_C01.mp4)
  • Link Gateway: https://watch.curiovault.site/go/quiz

--- [BƯỚC 1: CAPTION ĐĂNG BÀI - COPY TOÀN BỘ ĐOẠN DƯỚI] ---
Ross Geller hosting the highest-stakes personal trivia competition in sitcom history! 😂 The girls vs the boys for the apartment! Full uncut trivia battle in comments! #Friends #RossGeller #ApartmentQuiz #FriendsTV #MonicaGeller #ChandlerBing #ViralReels #ClassicSitcom

--- [BƯỚC 2: BÌNH LUẬN ĐẦU TIÊN & GHIM (FIRST COMMENT)] ---
David Schwimmer took this quizmaster role way too seriously 😂 Watch the full uncut 5-minute trivia contest here: https://watch.curiovault.site/go/quiz

--------------------------------------------------------------------------------

PAGE #02 / 19: [Celeb Hot Seat] (Profile 107)
  • Page ID: 61596512796868
  • Link Page: https://www.facebook.com/profile.php?id=61596512796868
  • Video: #B31_C02.mp4 (Desktop\\Batch_31_Ca_Khuya_23H_19_Reels\\#B31_C02.mp4)
  • Link Gateway: https://watch.curiovault.site/go/quiz

--- [BƯỚC 1: CAPTION ĐĂNG BÀI - COPY TOÀN BỘ ĐOẠN DƯỚI] ---
Chandler and Joey secretly conferring like master tacticians! 🃏 Knowing Monica's childhood camp nicknames with zero hesitation! Full quiz in comments! #Friends #ChandlerJoey #JoeyTribbiani #FriendsTrivia #SitcomLegends #ComedyClips #ViralVideo

--- [BƯỚC 2: BÌNH LUẬN ĐẦU TIÊN & GHIM (FIRST COMMENT)] ---
The boys really proved they knew the girls inside out 😂 Watch the full uncut video breakdown here: https://watch.curiovault.site/go/quiz

--------------------------------------------------------------------------------

PAGE #03 / 19: [Talkshow Bites Highlights] (Profile 125)
  • Page ID: 61596894920147
  • Link Page: https://www.facebook.com/profile.php?id=61596894920147
  • Video: #B31_C03.mp4 (Desktop\\Batch_31_Ca_Khuya_23H_19_Reels\\#B31_C03.mp4)
  • Link Gateway: https://watch.curiovault.site/go/quiz

--- [BƯỚC 1: CAPTION ĐĂNG BÀI - COPY TOÀN BỘ ĐOẠN DƯỚI] ---
Monica and Rachel bringing pure competitive ferocity! 😂 Remembering Joey's imaginary childhood friend Maurice the space cowboy! Full battle in comments! #Friends #RachelGreen #MonicaGeller #MauriceTheCowboy #SitcomGold #FunnyMoments #ReelsViral

--- [BƯỚC 2: BÌNH LUẬN ĐẦU TIÊN & GHIM (FIRST COMMENT)] ---
Maurice's profession was literally 'space cowboy' 😂 Catch the full uncut scene here: https://watch.curiovault.site/go/quiz

--------------------------------------------------------------------------------

PAGE #04 / 19: [The Famous Interview] (Profile 126)
  • Page ID: 61596489387431
  • Link Page: https://www.facebook.com/profile.php?id=61596489387431
  • Video: #B31_C04.mp4 (Desktop\\Batch_31_Ca_Khuya_23H_19_Reels\\#B31_C04.mp4)
  • Link Gateway: https://watch.curiovault.site/go/quiz

--- [BƯỚC 1: CAPTION ĐĂNG BÀI - COPY TOÀN BỘ ĐOẠN DƯỚI] ---
'What name appears on Chandler Bing's TV Guide?' 💀 Monica screaming the legendary answer with zero hesitation! Full classic clip in comments! #Friends #MissChanandlerBong #ChandlerBing #FriendsTVShow #MatthewPerry #SitcomQuotes #ViralReels

--- [BƯỚC 2: BÌNH LUẬN ĐẦU TIÊN & GHIM (FIRST COMMENT)] ---
'Actually, it's Miss Chanandler Bong!' 😭 Watch what happened next here: https://watch.curiovault.site/go/quiz

--------------------------------------------------------------------------------

PAGE #05 / 19: [Famous Faces Live] (Profile 107)
  • Page ID: 61596956276852
  • Link Page: https://www.facebook.com/profile.php?id=61596956276852
  • Video: #B31_C05.mp4 (Desktop\\Batch_31_Ca_Khuya_23H_19_Reels\\#B31_C05.mp4)
  • Link Gateway: https://watch.curiovault.site/go/quiz

--- [BƯỚC 1: CAPTION ĐĂNG BÀI - COPY TOÀN BỘ ĐOẠN DƯỚI] ---
Monica escalating the wager and betting her beloved two-bedroom apartment! 😱 Rachel's face when she realized what Monica just did! Full scene in comments! #Friends #MonicaWager #ApartmentBet #HighStakes #FriendsMemories #TelevisionHistory #Viral

--- [BƯỚC 2: BÌNH LUẬN ĐẦU TIÊN & GHIM (FIRST COMMENT)] ---
Rachel literally begged her not to bet the apartment 😭 Catch the full uncut video breakdown here: https://watch.curiovault.site/go/quiz

--------------------------------------------------------------------------------

PAGE #06 / 19: [Viral Celeb Bites] (Profile 125)
  • Page ID: 61596929965089
  • Link Page: https://www.facebook.com/profile.php?id=61596929965089
  • Video: #B31_C06.mp4 (Desktop\\Batch_31_Ca_Khuya_23H_19_Reels\\#B31_C06.mp4)
  • Link Gateway: https://watch.curiovault.site/go/quiz

--- [BƯỚC 1: CAPTION ĐĂNG BÀI - COPY TOÀN BỘ ĐOẠN DƯỚI] ---
The 30-second lightning round begins! ⚡ The boys listing all 11 of Monica's towel categories with time to spare! Full lightning round in comments! #Friends #LightningRound #MonicaTowels #RossTimer #ClassicComedy #NBCSitcoms #Trending

--- [BƯỚC 2: BÌNH LUẬN ĐẦU TIÊN & GHIM (FIRST COMMENT)] ---
'Everyday use, fancy, guest, fancy guest...' 😂 Watch the full uncut 5-minute quiz here: https://watch.curiovault.site/go/quiz

--------------------------------------------------------------------------------

PAGE #07 / 19: [Iconic Moments TV] (Profile 126)
  • Page ID: 61596944621980
  • Link Page: https://www.facebook.com/profile.php?id=61596944621980
  • Video: #B31_C07.mp4 (Desktop\\Batch_31_Ca_Khuya_23H_19_Reels\\#B31_C07.mp4)
  • Link Gateway: https://watch.curiovault.site/go/quiz

--- [BƯỚC 1: CAPTION ĐĂNG BÀI - COPY TOÀN BỘ ĐOẠN DƯỚI] ---
'What is Chandler Bing's actual job?!' 💀 Rachel panicking and screaming the greatest fake word in television history! Full iconic moment in comments! #Friends #Transponster #ChandlerJob #ThatsNotEvenAWord #SitcomGold #HilariousReels #MustWatch

--- [BƯỚC 2: BÌNH LUẬN ĐẦU TIÊN & GHIM (FIRST COMMENT)] ---
'THAT'S NOT EVEN A WORD!' 😭 Watch the full uncut trivia battle here: https://watch.curiovault.site/go/quiz

--------------------------------------------------------------------------------

PAGE #08 / 19: [Entertainment Spotlight] (Profile 107)
  • Page ID: 61596590218706
  • Link Page: https://www.facebook.com/profile.php?id=61596590218706
  • Video: #B31_C08.mp4 (Desktop\\Batch_31_Ca_Khuya_23H_19_Reels\\#B31_C08.mp4)
  • Link Gateway: https://watch.curiovault.site/go/quiz

--- [BƯỚC 1: CAPTION ĐĂNG BÀI - COPY TOÀN BỘ ĐOẠN DƯỚI] ---
The kitchen buzzer goes off and the apartment is officially gone! 😱 Courteney Cox and Jennifer Aniston's pure panic! Full scene in comments! #Friends #ApartmentLost #FriendsReactions #ComedyLegends #BestSitcomMoments #ViralVideo

--- [BƯỚC 2: BÌNH LUẬN ĐẦU TIÊN & GHIM (FIRST COMMENT)] ---
The moment they realized they actually had to pack up their apartment 😭 Watch the full uncut story here: https://watch.curiovault.site/go/quiz

--------------------------------------------------------------------------------

PAGE #09 / 19: [The Star Lounge] (Profile 125)
  • Page ID: 61596856525977
  • Link Page: https://www.facebook.com/profile.php?id=61596856525977
  • Video: #B31_C09.mp4 (Desktop\\Batch_31_Ca_Khuya_23H_19_Reels\\#B31_C09.mp4)
  • Link Gateway: https://watch.curiovault.site/go/quiz

--- [BƯỚC 1: CAPTION ĐĂNG BÀI - COPY TOÀN BỘ ĐOẠN DƯỚI] ---
Chandler and Joey riding the giant white ceramic dog into their brand new living room! 🐶 The greatest moving day victory ever! Full episode breakdown in comments! #Friends #PatTheDog #JoeyAndChandler #VictoryLap #ApartmentSwap #TVLegends #Viral

--- [BƯỚC 2: BÌNH LUẬN ĐẦU TIÊN & GHIM (FIRST COMMENT)] ---
Riding Pat the Dog like conquering heroes 😂 Catch the full uncut video breakdown here: https://watch.curiovault.site/go/quiz

--------------------------------------------------------------------------------
PHẦN 2: 10 FANPAGE CỦA PROFILE 3 (Hannah, Amelia, Sophia, Ella, Lily, Chloe, Charlotte, Emily, Grace, Evelyn)
Chủ đề: Friends: "We Were on a Break!" (Ross & Rachel Season 3 Breakup)
Link Gateway: https://watch.curiovault.site/go/break
--------------------------------------------------------------------------------

PAGE #10 / 19: [Evelyn Clark] (Profile 153)
  • Page ID: 61596397354966
  • Link Page: https://www.facebook.com/profile.php?id=61596397354966
  • Video: #B31_C10.mp4 (Desktop\\Batch_31_Ca_Khuya_23H_19_Reels\\#B31_C10.mp4)
  • Link Gateway: https://watch.curiovault.site/go/break

--- [BƯỚC 1: CAPTION ĐĂNG BÀI - COPY TOÀN BỘ ĐOẠN DƯỚI] ---
The morning after: Rachel discovers the truth about Ross and the Xerox girl! 💔 The silence in the room was devastating! Full uncut scene in comments! #Friends #RossAndRachel #WeWereOnABreak #TheMorningAfter #SitcomDrama #TVHistory #EmotionalScene

--- [BƯỚC 2: BÌNH LUẬN ĐẦU TIÊN & GHIM (FIRST COMMENT)] ---
28 million people watched this breakup live in 1997 💔 Watch the full uncut 2-minute scene here: https://watch.curiovault.site/go/break

--------------------------------------------------------------------------------

PAGE #11 / 19: [Hannah White] (Profile 153)
  • Page ID: 61597088725563
  • Link Page: https://www.facebook.com/profile.php?id=61597088725563
  • Video: #B31_C11.mp4 (Desktop\\Batch_31_Ca_Khuya_23H_19_Reels\\#B31_C11.mp4)
  • Link Gateway: https://watch.curiovault.site/go/break

--- [BƯỚC 1: CAPTION ĐĂNG BÀI - COPY TOÀN BỘ ĐOẠN DƯỚI] ---
Ross on his knees begging Rachel to forgive him! 😭 David Schwimmer's raw dramatic performance in a comedy series! Full confrontation in comments! #Friends #DavidSchwimmer #JenniferAniston #Heartbreak #ActingMasterclass #DramaticSitcom #ViralReels

--- [BƯỚC 2: BÌNH LUẬN ĐẦU TIÊN & GHIM (FIRST COMMENT)] ---
He was genuinely terrified of losing her 💔 Catch the full uncut scene here: https://watch.curiovault.site/go/break

--------------------------------------------------------------------------------

PAGE #12 / 19: [Amelia Smith] (Profile 153)
  • Page ID: 61597182591278
  • Link Page: https://www.facebook.com/profile.php?id=61597182591278
  • Video: #B31_C12.mp4 (Desktop\\Batch_31_Ca_Khuya_23H_19_Reels\\#B31_C12.mp4)
  • Link Gateway: https://watch.curiovault.site/go/break

--- [BƯỚC 1: CAPTION ĐĂNG BÀI - COPY TOÀN BỘ ĐOẠN DƯỚI] ---
'I used to think of you as somebody who would never, ever hurt me.' 💔 Jennifer Aniston's voice breaking shattered every viewer! Full scene in comments! #Friends #RachelGreenQuote #Heartbroken #SitcomHistory #RossAndRachelBreakup #MustWatch

--- [BƯỚC 2: BÌNH LUẬN ĐẦU TIÊN & GHIM (FIRST COMMENT)] ---
The moment the pedestal completely crumbled 💔 Watch the full uncut scene here: https://watch.curiovault.site/go/break

--------------------------------------------------------------------------------

PAGE #13 / 19: [Sophia Miller] (Profile 153)
  • Page ID: 61597120314096
  • Link Page: https://www.facebook.com/profile.php?id=61597120314096
  • Video: #B31_C13.mp4 (Desktop\\Batch_31_Ca_Khuya_23H_19_Reels\\#B31_C13.mp4)
  • Link Gateway: https://watch.curiovault.site/go/break

--- [BƯỚC 1: CAPTION ĐĂNG BÀI - COPY TOÀN BỘ ĐOẠN DƯỚI] ---
Ross erupting with the most debated four words in television history: 'WE WERE ON A BREAK!' 🔥 Who was actually right?! Debate in comments! #Friends #WeWereOnABreak #RelationshipDebate #RossGeller #90sTV #PopCultureDebate #Viral

--- [BƯỚC 2: BÌNH LUẬN ĐẦU TIÊN & GHIM (FIRST COMMENT)] ---
Was Ross technically right or did he betray her? 🔥 Settle the 30-year debate here: https://watch.curiovault.site/go/break

--------------------------------------------------------------------------------

PAGE #14 / 19: [Ella Thompson] (Profile 153)
  • Page ID: 61597090884193
  • Link Page: https://www.facebook.com/profile.php?id=61597090884193
  • Video: #B31_C14.mp4 (Desktop\\Batch_31_Ca_Khuya_23H_19_Reels\\#B31_C14.mp4)
  • Link Gateway: https://watch.curiovault.site/go/break

--- [BƯỚC 1: CAPTION ĐĂNG BÀI - COPY TOÀN BỘ ĐOẠN DƯỚI] ---
Rachel refusing to let semantics excuse emotional betrayal! 💔 'You replaced me in three hours!' Full emotional scene in comments! #Friends #RachelGreen #RelationshipTruths #HeartbreakMoments #ClassicTV #ViralReels

--- [BƯỚC 2: BÌNH LUẬN ĐẦU TIÊN & GHIM (FIRST COMMENT)] ---
Three hours after an argument is insane 😭 Watch the full uncut breakdown here: https://watch.curiovault.site/go/break

--------------------------------------------------------------------------------

PAGE #15 / 19: [Lily Davis] (Profile 153)
  • Page ID: 61596966810808
  • Link Page: https://www.facebook.com/profile.php?id=61596966810808
  • Video: #B31_C15.mp4 (Desktop\\Batch_31_Ca_Khuya_23H_19_Reels\\#B31_C15.mp4)
  • Link Gateway: https://watch.curiovault.site/go/break

--- [BƯỚC 1: CAPTION ĐĂNG BÀI - COPY TOÀN BỘ ĐOẠN DƯỚI] ---
Meanwhile the other four friends are trapped in Monica's bedroom eating organic leg wax! 😂 The genius comic relief during intense drama! Full clip in comments! #Friends #TrappedInBedroom #ChandlerJoeyMonicaPhoebe #SitcomWriting #HilariousScenes

--- [BƯỚC 2: BÌNH LUẬN ĐẦU TIÊN & GHIM (FIRST COMMENT)] ---
Eating leg wax while the golden couple crumbles 😂 Watch the full uncut clip here: https://watch.curiovault.site/go/break

--------------------------------------------------------------------------------

PAGE #16 / 19: [Chloe Martin] (Profile 153)
  • Page ID: 61596887164223
  • Link Page: https://www.facebook.com/profile.php?id=61596887164223
  • Video: #B31_C16.mp4 (Desktop\\Batch_31_Ca_Khuya_23H_19_Reels\\#B31_C16.mp4)
  • Link Gateway: https://watch.curiovault.site/go/break

--- [BƯỚC 1: CAPTION ĐĂNG BÀI - COPY TOÀN BỘ ĐOẠN DƯỚI] ---
Hours of agonizing arguments with no studio laugh track! 💔 Why this episode felt so terrifyingly real to millions of fans! Full scene in comments! #Friends #RawDrama #NoLaughTrack #TVHistory #FriendsNBC #RelationshipTragedy #ViralVideo

--- [BƯỚC 2: BÌNH LUẬN ĐẦU TIÊN & GHIM (FIRST COMMENT)] ---
Filming with zero audience laughter made it hurt twice as much 💔 Watch the full uncut scene here: https://watch.curiovault.site/go/break

--------------------------------------------------------------------------------

PAGE #17 / 19: [Charlotte Wilson] (Profile 153)
  • Page ID: 61596756939819
  • Link Page: https://www.facebook.com/profile.php?id=61596756939819
  • Video: #B31_C17.mp4 (Desktop\\Batch_31_Ca_Khuya_23H_19_Reels\\#B31_C17.mp4)
  • Link Gateway: https://watch.curiovault.site/go/break

--- [BƯỚC 1: CAPTION ĐĂNG BÀI - COPY TOÀN BỘ ĐOẠN DƯỚI] ---
Rachel points to the door: 'This can never be fixed.' 🚪 The final, painful conclusion to Ross and Rachel's Season 3 romance! Full scene in comments! #Friends #FinalGoodbye #PointsToTheDoor #SitcomFinale #IconicTV #TrendingReels

--- [BƯỚC 2: BÌNH LUẬN ĐẦU TIÊN & GHIM (FIRST COMMENT)] ---
When you know it's truly over 💔 Watch the full uncut 2-minute scene here: https://watch.curiovault.site/go/break

--------------------------------------------------------------------------------

PAGE #18 / 19: [Emily Thomas] (Profile 153)
  • Page ID: 61596728021062
  • Link Page: https://www.facebook.com/profile.php?id=61596728021062
  • Video: #B31_C18.mp4 (Desktop\\Batch_31_Ca_Khuya_23H_19_Reels\\#B31_C18.mp4)
  • Link Gateway: https://watch.curiovault.site/go/break

--- [BƯỚC 1: CAPTION ĐĂNG BÀI - COPY TOÀN BỘ ĐOẠN DƯỚI] ---
Ross standing alone in the hallway processing that his dream relationship is officially dead! 💔 David Schwimmer's tragic stillness! Full breakdown in comments! #Friends #RossAlone #HallwayScene #Crushed #SitcomMemories #Heartbreak #ViralReels

--- [BƯỚC 2: BÌNH LUẬN ĐẦU TIÊN & GHIM (FIRST COMMENT)] ---
The heaviest silence in sitcom history 💔 Catch the full uncut scene here: https://watch.curiovault.site/go/break

--------------------------------------------------------------------------------

PAGE #19 / 19: [Grace Moore] (Profile 153)
  • Page ID: 61596601786847
  • Link Page: https://www.facebook.com/profile.php?id=61596601786847
  • Video: #B31_C19.mp4 (Desktop\\Batch_31_Ca_Khuya_23H_19_Reels\\#B31_C19.mp4)
  • Link Gateway: https://watch.curiovault.site/go/break

--- [BƯỚC 1: CAPTION ĐĂNG BÀI - COPY TOÀN BỘ ĐOẠN DƯỚI] ---
The apartment door clicks shut... and an era ends. 🚪 Thirty years later, the debate still rages on across the world! Full iconic breakdown in comments! #Friends #WeWereOnABreak #DoorCloses #SitcomLegends #PopCultureHistory #ViralMoments

--- [BƯỚC 2: BÌNH LUẬN ĐẦU TIÊN & GHIM (FIRST COMMENT)] ---
The single most famous breakup in modern television history 💔 Watch the full uncut video breakdown here: https://watch.curiovault.site/go/break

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
    # Friends Quiz (9 clips)
    {"code": "#B31_C01", "src": quiz_src, "start": 10.0, "end": 40.0, "top": "ROSS HOSTS THE ULTIMATE FRIENDS TRIVIA CONTEST", "bot": "THE GIRLS VS THE BOYS FOR TOTAL APARTMENT DOMINATION"},
    {"code": "#B31_C02", "src": quiz_src, "start": 40.0, "end": 70.0, "top": "CHANDLER AND JOEY CONFERRING IN SECRET", "bot": "THE BOYS GUESS MONICA'S CHILDHOOD NICKNAMES WITH EASE"},
    {"code": "#B31_C03", "src": quiz_src, "start": 70.0, "end": 100.0, "top": "MONICA AND RACHEL BRINGING THEIR GAME FACES", "bot": "REMEMBERING JOEY'S IMAGINARY FRIEND MAURICE THE COWBOY"},
    {"code": "#B31_C04", "src": quiz_src, "start": 100.0, "end": 130.0, "top": "WHOSE NAME IS ON CHANDLER'S WEEKLY TV GUIDE?", "bot": "'MISS CHANANDLER BONG!' / 'ACTUALLY IT'S MISS CHANANDLER BONG'"},
    {"code": "#B31_C05", "src": quiz_src, "start": 130.0, "end": 160.0, "top": "MONICA RAISING THE WAGER: RISKING THE APARTMENT", "bot": "IF THE BOYS WIN THEY TAKE MONICA'S TWO-BEDROOM SANCTUARY"},
    {"code": "#B31_C06", "src": quiz_src, "start": 160.0, "end": 190.0, "top": "THE THIRTY-SECOND LIGHTNING ROUND BEGINS", "bot": "THE BOYS NAME ALL ELEVEN OF MONICA'S TOWEL CATEGORIES"},
    {"code": "#B31_C07", "src": quiz_src, "start": 190.0, "end": 220.0, "top": "THE FINAL QUESTION: WHAT IS CHANDLER BING'S JOB?", "bot": "'HE'S A TRANSPONSTER!' / 'THAT'S NOT EVEN A WORD!'"},
    {"code": "#B31_C08", "src": quiz_src, "start": 220.0, "end": 250.0, "top": "THE KITCHEN TIMER BUZZES: THE GIRLS LOSE THE CONTEST", "bot": "RACHEL AND MONICA SCREAMING IN ABSOLUTE DISBELIEF"},
    {"code": "#B31_C09", "src": quiz_src, "start": 250.0, "end": 285.0, "top": "CHANDLER AND JOEY RIDING PAT THE DOG INTO APARTMENT 20", "bot": "THE GREATEST APARTMENT SWAP IN TELEVISION SITCOM HISTORY"},

    # Friends Break (10 clips)
    {"code": "#B31_C10", "src": break_src, "start": 5.0, "end": 25.0, "top": "ROSS AND RACHEL: THE MORNING AFTER CONFRONTATION", "bot": "THE EXACT MOMENT RACHEL LEARNS ABOUT THE XEROX GIRL"},
    {"code": "#B31_C11", "src": break_src, "start": 20.0, "end": 40.0, "top": "ROSS ON HIS KNEES BEGGING FOR FORGIVENESS", "bot": "'I WAS TERRIFIED OF LOSING YOU AND I MADE A TERRIBLE MISTAKE'"},
    {"code": "#B31_C12", "src": break_src, "start": 35.0, "end": 55.0, "top": "RACHEL WEEPING IN ANGUISH: 'I THOUGHT YOU'D NEVER HURT ME'", "bot": "SHATTERING THREE SEASONS OF TV'S GREATEST ROMANCE"},
    {"code": "#B31_C13", "src": break_src, "start": 50.0, "end": 70.0, "top": "ROSS ERUPTS WITH THE DEFINING 90S EXCUSE", "bot": "'WE WERE ON A BREAK!' DIVIDED AN ENTIRE GENERATION"},
    {"code": "#B31_C14", "src": break_src, "start": 65.0, "end": 85.0, "top": "RACHEL REJECTS THE LEGALISTIC EXCUSES", "bot": "'HOW COULD YOU REPLACE ME WITH SOMEONE ELSE IN THREE HOURS?'"},
    {"code": "#B31_C15", "src": break_src, "start": 80.0, "end": 100.0, "top": "THE OTHER FOUR FRIENDS ARE TRAPPED IN MONICA'S BEDROOM", "bot": "EATING LEG WAX AND WHISPERING IN HORROR BEHIND THE DOOR"},
    {"code": "#B31_C16", "src": break_src, "start": 95.0, "end": 115.0, "top": "HOURS OF AGONIZING ARGUMENT AS THE NIGHT WEARS ON", "bot": "DAVID SCHWIMMER AND JENNIFER ANISTON'S RAW ACTING TOUR DE FORCE"},
    {"code": "#B31_C17", "src": break_src, "start": 105.0, "end": 125.0, "top": "RACHEL POINTS TO THE DOOR: 'THIS CAN NEVER BE FIXED'", "bot": "BRINGING THE GOLDEN ERA OF ROSS AND RACHEL TO AN END"},
    {"code": "#B31_C18", "src": break_src, "start": 115.0, "end": 135.0, "top": "ROSS STANDS ALONE IN THE EMPTY HALLWAY", "bot": "THE REALIZATION THAT HIS DEEPEST INSECURITY RUINED HIS LIFE"},
    {"code": "#B31_C19", "src": break_src, "start": 120.0, "end": 137.0, "top": "THE APARTMENT DOOR CLICKS SHUT FOREVER", "bot": "OVER 28 MILLION VIEWERS WATCHED THE DEFINING BREAKUP OF THE 90S"}
]

total = len(tasks)
print(f"Starting rendering Batch 31: {total} clips...")

for idx, t in enumerate(tasks, start=1):
    code = t["code"]
    desktop_file = DESKTOP_DIR / f"{code}.mp4"
    package_file = STUDIO_PACKAGE_DIR / f"{code}.mp4"
    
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
