from pathlib import Path

p = Path("app/src/main/java/com/lloyduniverse/app/MainActivity.kt")
s = p.read_text(encoding="utf-8")
s = s.replace(
'''private data class Series(val title: String, val subtitle: String, val type: String)
private val catalog = listOf(
    Series("The Greatest Estate Developer", "Lloyd Frontera • القصة الرئيسية", "MAIN STORY"),
    Series("Side Stories", "القصص الجانبية والروايات الإضافية", "EXTRA"),
    Series("Related works", "أعمال يُشار إلى ارتباطها — غير مؤكدة رسمياً", "RELATED")
)''',
'''private data class Series(val title: String, val subtitle: String, val type: String, val era: String, val note: String)
private val catalog = listOf(
    Series("What a Bountiful Harvest, Demon Lord!", "ما أعظم هذا الحصاد أيها اللورد الشيطاني!", "PREQUEL", "قبل قصة لويد", "عمل سابق زمنياً في العالم المشترك، وتظهر علاقته بعالم The Greatest Estate Developer في قواعد بيانات السلاسل."),
    Series("I Became the Chef of the Dragon King", "أصبحت طاهي ملك التنانين", "RELATED STORY", "زمنه الدقيق غير محسوم", "عمل مرتبط بالعالم نفسه وفق قواعد بيانات علاقات السلاسل؛ ترتيب أحداثه الدقيق غير مؤكد."),
    Series("The Greatest Estate Developer", "لويد فرونتيرا • القصة الرئيسية", "MAIN STORY", "القصة الرئيسية", "قصة سوهو كيم الذي يستيقظ داخل جسد لويد فرونتيرا."),
    Series("The Apothecary Prince", "الأمير بائع الدواء • The Crown Prince That Sells Medicine", "SEQUEL", "بعد قصة لويد", "يُشار إليه كعمل لاحق في العالم المشترك، وتدور أحداثه بعد أجيال من القصة الرئيسية.")
)''')
s = s.replace('Main story, extras and reading guides', 'Four connected stories across one fantasy world')
s = s.replace('القصة الرئيسية والقصص الإضافية ودليل القراءة', 'أربع قصص مترابطة داخل عالم فانتازيا واحد')
s = s.replace("Start Lloyd's journey here.", "Explore the connected universe.")
s = s.replace("ابدأ رحلة لويد من هنا.", "اكتشف العالم المشترك وقصصه.")
s = s.replace("Download authorized files once, then read offline.", "Browse connected manhwa and keep authorized chapters offline.")
s = s.replace("نزّل الملفات المسموح بها مرة واحدة واقرأها دون إنترنت.", "تصفّح المانهوا المرتبطة واحتفظ بالفصول المسموح بها دون إنترنت.")
s = s.replace('Text(if (english) series.type else series.subtitle, color = Muted, fontSize = 10.sp)', 'Text(if (english) series.era else series.subtitle, color = Muted, fontSize = 10.sp)')
s = s.replace('''Text(series.subtitle, color = Muted)
        Spacer(Modifier.height(18.dp))''', '''Text(series.subtitle, color = Muted)
        Spacer(Modifier.height(10.dp))
        Text(if (english) series.era else series.type, color = Gold, fontSize = 11.sp)
        Spacer(Modifier.height(12.dp))
        Text(series.note, color = Muted, fontSize = 13.sp, lineHeight = 20.sp)
        Spacer(Modifier.height(18.dp))''')
s = s.replace('''val steps = if (english) listOf(
            "1. The Greatest Estate Developer — read the main story from chapter 1 in order.",
            "2. Side stories — read after finishing the main story, unless the official publisher specifies another order.",
            "3. Related works — keep separate for now. A shared universe or crossover has not been verified here."
        ) else listOf(
            "١. The Greatest Estate Developer — ابدأ من الفصل الأول واقرأ القصة الرئيسية بالترتيب.",
            "٢. القصص الجانبية — اقرأها بعد إنهاء القصة الرئيسية، إلا إذا حدّد الناشر ترتيباً مختلفاً.",
            "٣. الأعمال المرتبطة — اجعلها منفصلة حالياً؛ لم يتم تأكيد وجود عالم مشترك أو تقاطع رسمي هنا."
        )''',
'''val steps = if (english) listOf(
            "1. What a Bountiful Harvest, Demon Lord! — suggested first; it is set before Lloyd's era.",
            "2. I Became the Chef of the Dragon King — connected story; exact placement in the timeline is not confirmed.",
            "3. The Greatest Estate Developer — Lloyd Frontera's main story.",
            "4. The Apothecary Prince (The Crown Prince That Sells Medicine) — suggested after Lloyd's era."
        ) else listOf(
            "١. What a Bountiful Harvest, Demon Lord! — يُقترح البدء به؛ أحداثه قبل عصر لويد.",
            "٢. I Became the Chef of the Dragon King — قصة مرتبطة، لكن موقعها الدقيق في الخط الزمني غير مؤكد.",
            "٣. The Greatest Estate Developer — قصة لويد فرونتيرا الرئيسية.",
            "٤. The Apothecary Prince (The Crown Prince That Sells Medicine) — يُقترح قراءته بعد عصر لويد."
        )''')
s = s.replace('''Note: this guide is intentionally conservative. It does not label unverified titles as official sequels.''', '''Reading order is a suggested timeline, not a publisher-confirmed mandatory order. Some chronology details remain uncertain.''')
s = s.replace('''ملحوظة: الدليل متحفظ عمداً، ولا يعتبر الأعمال غير المؤكدة أجزاءً رسمية أو تكملة للقصة.''', '''هذا ترتيب زمني مقترح وليس ترتيباً إلزامياً مؤكداً من الناشر؛ بعض تفاصيل التوقيت ما زالت غير محسومة.''')
s = s.replace('Text("0.3.0", color = Gold)', 'Text("0.4.0 • Shared Universe Edition", color = Gold)')
s = s.replace('''مكتبة مستقلة من صنع المعجبين. استخدم فقط المحتوى والروابط التي تملك صلاحية الوصول إليها وتنزيلها.''', '''مكتبة مستقلة من صنع المعجبين تجمع الأعمال المعروفة المرتبطة بعالم The Greatest Estate Developer. استخدم فقط المحتوى والروابط التي تملك صلاحية الوصول إليها وتنزيلها.''')
p.write_text(s, encoding="utf-8")

g = Path("app/build.gradle.kts")
gs = g.read_text(encoding="utf-8").replace("versionCode = 3", "versionCode = 4").replace('versionName = "0.3.0"', 'versionName = "0.4.0"')
gs = gs.replace(
'''    compileSdk = 35
    defaultConfig {''',
'''    compileSdk = 35
    compileOptions {
        sourceCompatibility = JavaVersion.VERSION_17
        targetCompatibility = JavaVersion.VERSION_17
    }
    defaultConfig {''')
gs = gs.replace(
'''    buildFeatures { compose = true }
}
dependencies {''',
'''    buildFeatures { compose = true }
}

kotlin {
    jvmToolchain(17)
}

dependencies {''')
g.write_text(gs, encoding="utf-8")

readme = Path("README_AR.md")
if readme.exists():
    rs = readme.read_text(encoding="utf-8").replace("Lloyd Universe 0.3.0", "Lloyd Universe 0.4.0")
    rs = rs.replace("قسم «ترتيب القصة» مع توضيح أن الأعمال ذات الصلة غير مؤكدة رسمياً.", "مكتبة لأربع مانهوا مرتبطة بالعالم المشترك، مع دليل ترتيب زمني مقترح.")
    readme.write_text(rs, encoding="utf-8")
