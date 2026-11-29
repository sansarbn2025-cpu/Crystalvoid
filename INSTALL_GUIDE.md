# Crystalvoid - GitHub-ээр jar бүтээж суулгах (маш энгийн)

## A. GitHub дээр jar бүтээх (нэг удаа)
1. `Crystalvoid-Complete-Source.zip` файлаа компьютер дээрээ **задал** (Extract). Гарсан `Crystalvoid` хавтас дотор `.github`, `src`, `tools`, `build.gradle` гэх мэт файлууд байна.
   (Mac: нуугдмал `.github` хавтсыг харахын тулд Finder дээр `Cmd + Shift + .` дарна.)
2. https://github.com дээр нэвтэрч, баруун дээд буланд **+** → **New repository** дар. Нэр нь `Crystalvoid`, **Public** сонгоод **Create repository** дар.
3. Шинэ repository дээр **"uploading an existing file"** холбоосыг дар.
4. Задалсан `Crystalvoid` хавтас **доторх бүх зүйлийг** (`.github`, `src`, `tools`, `build.gradle`, `gradle.properties`, `settings.gradle`, ...) сонгоод хөтчийн цонх руу чирж оруул. `.github` хавтас заавал орсон байх ёстой.
5. Доороос **Commit changes** дар.
6. **Actions** таб руу ор. "Build Crystalvoid" ажиллаж эхэлнэ (3-8 минут). Хэрэв "Workflows aren't being run" гэвэл **"I understand my workflows, go ahead and enable them"** дар.
7. Ногоон ✔ гарсны дараа:
   * **Хамгийн хялбар:** repository-ийн нүүр хуудасны баруун талын **Releases** хэсгээс `Crystalvoid-1.21.4.jar`-г шууд татна.
   * Эсвэл Actions → тухайн ажиллагаа → доод талын **Artifacts** → `Crystalvoid-1.21.4-jar` (ZIP, дотор нь jar байна).
8. Улаан ✘ гарвал: тухайн ажиллагааг нээж алдааны лог (Build mod алхам)-г хуулж надад явуул. Би засна.

## B. Minecraft дээр суулгах
1. Fabric Loader (1.21.4 хувилбарт) болон **Fabric API**-г суулга (https://fabricmc.net, https://modrinth.com/mod/fabric-api).
2. `Crystalvoid-1.21.4.jar`-г Minecraft-ийн `mods` хавтас руу хуул:
   * Windows: `Win + R` → `%appdata%\.minecraft\mods`
   * Mac: `~/Library/Application Support/minecraft/mods`
   * Linux: `~/.minecraft/mods`
3. Minecraft-ийг Fabric 1.21.4 profile-оор (Java 21) нээ. Шинэ ертөнц үүсгэ.

## C. Тоглох
* Creative: "Crystalvoid" tab-аас Void Crystal Frame, Void Crystal авна.
* Survival: Overworld-ийн гүнээс (Y -64…16) Void Crystal Ore олж (төмөр/илүү хүрз хэрэгтэй) ухна → 2 Void Crystal + 2 Void Stone-оос 4 Void Crystal Frame хийнэ.
* Frame-ийг босоо тэгш өнцөгт хэлбэрээр (дотор нь хамгийн багадаа 2 өргөн x 3 өндөр) босгож, Void Crystal-аар баруун товшино. Портал асна. Дотор нь алхвал Crystalvoid-д орно.
