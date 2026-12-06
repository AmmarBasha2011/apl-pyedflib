"""مولّد تلقائياً — مكتبة pyedflib لـ APL.

مكتبة pyedflib للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyedflib، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYEDFLIB_FUNCS = {
    "بيدفليب_هيغليفيل_أسقط_تشانيلس": "pyedflib.highlevel.drop_channels",
    "بيدفليب_هيغليفيل_اقرأ_يدف": "pyedflib.highlevel.read_edf",
    "بيدفليب_هيغليفيل_اقرأ_يدف_هيدير": "pyedflib.highlevel.read_edf_header",
    "بيدفليب_هيغليفيل_اكتب_يدف": "pyedflib.highlevel.write_edf",
    "بيدفليب_هيغليفيل_اكتب_يدف_كويك": "pyedflib.highlevel.write_edf_quick",
    "بيدفليب_هيغليفيل_انونيميز_يدف": "pyedflib.highlevel.anonymize_edf",
    "بيدفليب_هيغليفيل_تشانج_بولاريتي": "pyedflib.highlevel.change_polarity",
    "بيدفليب_هيغليفيل_تقدم": "pyedflib.highlevel.tqdm",
    "بيدفليب_هيغليفيل_ديج_2_فيس": "pyedflib.highlevel.dig2phys",
    "بيدفليب_هيغليفيل_رينام_تشانيلس": "pyedflib.highlevel.rename_channels",
    "بيدفليب_هيغليفيل_فيس_2_ديج": "pyedflib.highlevel.phys2dig",
    "بيدفليب_هيغليفيل_كروب_يدف": "pyedflib.highlevel.crop_edf",
    "بيدفليب_هيغليفيل_كومبار_يدف": "pyedflib.highlevel.compare_edf",
    "بيدفليب_هيغليفيل_ماك_سيجنال_هيدير": "pyedflib.highlevel.make_signal_header",
    "بيدفليب_هيغليفيل_ماك_سيجنال_هيديرس": "pyedflib.highlevel.make_signal_headers",
    "بيدفليب_هيغليفيل_ماك_هيدير": "pyedflib.highlevel.make_header",
    "بيدفليب_يدفريدير_يدف_ريدير": "pyedflib.edfreader.EdfReader",
    "بيدفليب_يدفريدير_يدف_ريدير_أغلق": "pyedflib.edfreader.EdfReader.close",
    "بيدفليب_يدفريدير_يدف_ريدير_اقرأ_انوتاتيونس": "pyedflib.edfreader.EdfReader.readAnnotations",
    "بيدفليب_يدفريدير_يدف_ريدير_اقرأ_سيجنال": "pyedflib.edfreader.EdfReader.readSignal",
    "بيدفليب_يدفريدير_يدف_ريدير_جلب_N_سامبليس": "pyedflib.edfreader.EdfReader.getNSamples",
    "بيدفليب_يدفريدير_يدف_ريدير_جلب_ادمينكود": "pyedflib.edfreader.EdfReader.getAdmincode",
    "بيدفليب_يدفريدير_يدف_ريدير_جلب_باتينت_اديتيونال": "pyedflib.edfreader.EdfReader.getPatientAdditional",
    "بيدفليب_يدفريدير_يدف_ريدير_جلب_باتينت_اسم": "pyedflib.edfreader.EdfReader.getPatientName",
    "بيدفليب_يدفريدير_يدف_ريدير_جلب_باتينت_كود": "pyedflib.edfreader.EdfReader.getPatientCode",
    "بيدفليب_يدفريدير_يدف_ريدير_جلب_بريفيلتير": "pyedflib.edfreader.EdfReader.getPrefilter",
    "بيدفليب_يدفريدير_يدف_ريدير_جلب_بيرثدات": "pyedflib.edfreader.EdfReader.getBirthdate",
    "بيدفليب_يدفريدير_يدف_ريدير_جلب_ترانسدوسير": "pyedflib.edfreader.EdfReader.getTransducer",
    "بيدفليب_يدفريدير_يدف_ريدير_جلب_تيتشنيسيان": "pyedflib.edfreader.EdfReader.getTechnician",
    "بيدفليب_يدفريدير_يدف_ريدير_جلب_جيندير": "pyedflib.edfreader.EdfReader.getGender",
    "بيدفليب_يدفريدير_يدف_ريدير_جلب_ديجيتال_ماكسيموم": "pyedflib.edfreader.EdfReader.getDigitalMaximum",
    "بيدفليب_يدفريدير_يدف_ريدير_جلب_ديجيتال_مينيموم": "pyedflib.edfreader.EdfReader.getDigitalMinimum",
    "بيدفليب_يدفريدير_يدف_ريدير_جلب_ريكوردينج_اديتيونال": "pyedflib.edfreader.EdfReader.getRecordingAdditional",
    "بيدفليب_يدفريدير_يدف_ريدير_جلب_ستارتداتيتيم": "pyedflib.edfreader.EdfReader.getStartdatetime",
    "بيدفليب_يدفريدير_يدف_ريدير_جلب_سيجنال_لابيلس": "pyedflib.edfreader.EdfReader.getSignalLabels",
    "بيدفليب_يدفريدير_يدف_ريدير_جلب_سيجنال_هيدير": "pyedflib.edfreader.EdfReader.getSignalHeader",
    "بيدفليب_يدفريدير_يدف_ريدير_جلب_سيجنال_هيديرس": "pyedflib.edfreader.EdfReader.getSignalHeaders",
    "بيدفليب_يدفريدير_يدف_ريدير_جلب_سيكس": "pyedflib.edfreader.EdfReader.getSex",
    "بيدفليب_يدفريدير_يدف_ريدير_جلب_عينة_فريكوينسي": "pyedflib.edfreader.EdfReader.getSampleFrequency",
    "بيدفليب_يدفريدير_يدف_ريدير_جلب_عينة_فريكوينسيس": "pyedflib.edfreader.EdfReader.getSampleFrequencies",
    "بيدفليب_يدفريدير_يدف_ريدير_جلب_فيسيكال_ديمينسيون": "pyedflib.edfreader.EdfReader.getPhysicalDimension",
    "بيدفليب_يدفريدير_يدف_ريدير_جلب_فيسيكال_ماكسيموم": "pyedflib.edfreader.EdfReader.getPhysicalMaximum",
    "بيدفليب_يدفريدير_يدف_ريدير_جلب_فيسيكال_مينيموم": "pyedflib.edfreader.EdfReader.getPhysicalMinimum",
    "بيدفليب_يدفريدير_يدف_ريدير_جلب_لابيل": "pyedflib.edfreader.EdfReader.getLabel",
    "بيدفليب_يدفريدير_يدف_ريدير_جلب_ملف_دوراتيون": "pyedflib.edfreader.EdfReader.getFileDuration",
    "بيدفليب_يدفريدير_يدف_ريدير_جلب_هيدير": "pyedflib.edfreader.EdfReader.getHeader",
    "بيدفليب_يدفريدير_يدف_ريدير_جلب_يكويبمينت": "pyedflib.edfreader.EdfReader.getEquipment",
    "بيدفليب_يدفريدير_يدف_ريدير_ملف_معلومات": "pyedflib.edfreader.EdfReader.file_info",
    "بيدفليب_يدفريدير_يدف_ريدير_ملف_معلومات_لونج": "pyedflib.edfreader.EdfReader.file_info_long",
    "بيدفليب_يدفوريتير_تشانيل_دويس_نوت_يكسيست": "pyedflib.edfwriter.ChannelDoesNotExist",
    "بيدفليب_يدفوريتير_تشيك_سيجنال_هيدير_كوريكت": "pyedflib.edfwriter.check_signal_header_correct",
    "بيدفليب_يدفوريتير_تشيك_هل_اسي": "pyedflib.edfwriter.check_is_ascii",
    "بيدفليب_يدفوريتير_جيندير_2_صحيح": "pyedflib.edfwriter.gender2int",
    "بيدفليب_يدفوريتير_دو": "pyedflib.edfwriter.du",
    "بيدفليب_يدفوريتير_سيكس_2_صحيح": "pyedflib.edfwriter.sex2int",
    "بيدفليب_يدفوريتير_ورونج_ينبوت_حجم": "pyedflib.edfwriter.WrongInputSize",
    "بيدفليب_يدفوريتير_يدف_وريتير": "pyedflib.edfwriter.EdfWriter",
    "بيدفليب_يدفوريتير_يدف_وريتير_أغلق": "pyedflib.edfwriter.EdfWriter.close",
    "بيدفليب_يدفوريتير_يدف_وريتير_اكتب_انوتاتيون": "pyedflib.edfwriter.EdfWriter.writeAnnotation",
    "بيدفليب_يدفوريتير_يدف_وريتير_اكتب_ديجيتال_سامبليس": "pyedflib.edfwriter.EdfWriter.writeDigitalSamples",
    "بيدفليب_يدفوريتير_يدف_وريتير_اكتب_ديجيتال_شورت_سامبليس": "pyedflib.edfwriter.EdfWriter.writeDigitalShortSamples",
    "بيدفليب_يدفوريتير_يدف_وريتير_اكتب_سامبليس": "pyedflib.edfwriter.EdfWriter.writeSamples",
    "بيدفليب_يدفوريتير_يدف_وريتير_اكتب_فيسيكال_سامبليس": "pyedflib.edfwriter.EdfWriter.writePhysicalSamples",
    "بيدفليب_يدفوريتير_يدف_وريتير_بلوك_اكتب_ديجيتال_سامبليس": "pyedflib.edfwriter.EdfWriter.blockWriteDigitalSamples",
    "بيدفليب_يدفوريتير_يدف_وريتير_بلوك_اكتب_ديجيتال_شورت_سامبليس": "pyedflib.edfwriter.EdfWriter.blockWriteDigitalShortSamples",
    "بيدفليب_يدفوريتير_يدف_وريتير_بلوك_اكتب_فيسيكال_سامبليس": "pyedflib.edfwriter.EdfWriter.blockWritePhysicalSamples",
    "بيدفليب_يدفوريتير_يدف_وريتير_جلب_سمب_بير_ريكورد": "pyedflib.edfwriter.EdfWriter.get_smp_per_record",
    "بيدفليب_يدفوريتير_يدف_وريتير_حدّث_هيدير": "pyedflib.edfwriter.EdfWriter.update_header",
    "بيدفليب_يدفوريتير_يدف_وريتير_ضبط_ادمينكود": "pyedflib.edfwriter.EdfWriter.setAdmincode",
    "بيدفليب_يدفوريتير_يدف_وريتير_ضبط_باتينت_اديتيونال": "pyedflib.edfwriter.EdfWriter.setPatientAdditional",
    "بيدفليب_يدفوريتير_يدف_وريتير_ضبط_باتينت_اسم": "pyedflib.edfwriter.EdfWriter.setPatientName",
    "بيدفليب_يدفوريتير_يدف_وريتير_ضبط_باتينت_كود": "pyedflib.edfwriter.EdfWriter.setPatientCode",
    "بيدفليب_يدفوريتير_يدف_وريتير_ضبط_بريفيلتير": "pyedflib.edfwriter.EdfWriter.setPrefilter",
    "بيدفليب_يدفوريتير_يدف_وريتير_ضبط_بيرثدات": "pyedflib.edfwriter.EdfWriter.setBirthdate",
    "بيدفليب_يدفوريتير_يدف_وريتير_ضبط_ترانسدوسير": "pyedflib.edfwriter.EdfWriter.setTransducer",
    "بيدفليب_يدفوريتير_يدف_وريتير_ضبط_تيتشنيسيان": "pyedflib.edfwriter.EdfWriter.setTechnician",
    "بيدفليب_يدفوريتير_يدف_وريتير_ضبط_جيندير": "pyedflib.edfwriter.EdfWriter.setGender",
    "بيدفليب_يدفوريتير_يدف_وريتير_ضبط_داتاريكورد_دوراتيون": "pyedflib.edfwriter.EdfWriter.setDatarecordDuration",
    "بيدفليب_يدفوريتير_يدف_وريتير_ضبط_ديجيتال_ماكسيموم": "pyedflib.edfwriter.EdfWriter.setDigitalMaximum",
    "بيدفليب_يدفوريتير_يدف_وريتير_ضبط_ديجيتال_مينيموم": "pyedflib.edfwriter.EdfWriter.setDigitalMinimum",
    "بيدفليب_يدفوريتير_يدف_وريتير_ضبط_رقم_من_انوتاتيون_سيجنالس": "pyedflib.edfwriter.EdfWriter.set_number_of_annotation_signals",
    "بيدفليب_يدفوريتير_يدف_وريتير_ضبط_ريكوردينج_اديتيونال": "pyedflib.edfwriter.EdfWriter.setRecordingAdditional",
    "بيدفليب_يدفوريتير_يدف_وريتير_ضبط_سامبليفريكوينسي": "pyedflib.edfwriter.EdfWriter.setSamplefrequency",
    "بيدفليب_يدفوريتير_يدف_وريتير_ضبط_ستارتداتيتيم": "pyedflib.edfwriter.EdfWriter.setStartdatetime",
    "بيدفليب_يدفوريتير_يدف_وريتير_ضبط_سيجنال_هيدير": "pyedflib.edfwriter.EdfWriter.setSignalHeader",
    "بيدفليب_يدفوريتير_يدف_وريتير_ضبط_سيجنال_هيديرس": "pyedflib.edfwriter.EdfWriter.setSignalHeaders",
    "بيدفليب_يدفوريتير_يدف_وريتير_ضبط_سيكس": "pyedflib.edfwriter.EdfWriter.setSex",
    "بيدفليب_يدفوريتير_يدف_وريتير_ضبط_فيسيكال_ديمينسيون": "pyedflib.edfwriter.EdfWriter.setPhysicalDimension",
    "بيدفليب_يدفوريتير_يدف_وريتير_ضبط_فيسيكال_ماكسيموم": "pyedflib.edfwriter.EdfWriter.setPhysicalMaximum",
    "بيدفليب_يدفوريتير_يدف_وريتير_ضبط_فيسيكال_مينيموم": "pyedflib.edfwriter.EdfWriter.setPhysicalMinimum",
    "بيدفليب_يدفوريتير_يدف_وريتير_ضبط_لابيل": "pyedflib.edfwriter.EdfWriter.setLabel",
    "بيدفليب_يدفوريتير_يدف_وريتير_ضبط_هيدير": "pyedflib.edfwriter.EdfWriter.setHeader",
    "بيدفليب_يدفوريتير_يدف_وريتير_ضبط_يكويبمينت": "pyedflib.edfwriter.EdfWriter.setEquipment",
}

PYEDFLIB_CONSTS = {
    "بيدفليب_CHECK_FILE_SIZE": "pyedflib.CHECK_FILE_SIZE",
    "بيدفليب_DO_NOT_CHECK_FILE_SIZE": "pyedflib.DO_NOT_CHECK_FILE_SIZE",
    "بيدفليب_DO_NOT_READ_انوتاتيونس": "pyedflib.DO_NOT_READ_ANNOTATIONS",
    "بيدفليب_READ_ALL_انوتاتيونس": "pyedflib.READ_ALL_ANNOTATIONS",
    "بيدفليب_READ_انوتاتيونس": "pyedflib.READ_ANNOTATIONS",
    "بيدفليب_ريبير_FILE_SIZE_IF_WRONG": "pyedflib.REPAIR_FILE_SIZE_IF_WRONG",
    "بيدفليب_فيليتيب_BDF": "pyedflib.FILETYPE_BDF",
    "بيدفليب_فيليتيب_EDF": "pyedflib.FILETYPE_EDF",
    "بيدفليب_فيليتيب_بدفبلوس": "pyedflib.FILETYPE_BDFPLUS",
    "بيدفليب_فيليتيب_يدفبلوس": "pyedflib.FILETYPE_EDFPLUS",
    "بيدفليب_يدفريدير_CHECK_FILE_SIZE": "pyedflib.edfreader.CHECK_FILE_SIZE",
    "بيدفليب_يدفريدير_DO_NOT_CHECK_FILE_SIZE": "pyedflib.edfreader.DO_NOT_CHECK_FILE_SIZE",
    "بيدفليب_يدفريدير_DO_NOT_READ_انوتاتيونس": "pyedflib.edfreader.DO_NOT_READ_ANNOTATIONS",
    "بيدفليب_يدفريدير_READ_ALL_انوتاتيونس": "pyedflib.edfreader.READ_ALL_ANNOTATIONS",
    "بيدفليب_يدفريدير_READ_انوتاتيونس": "pyedflib.edfreader.READ_ANNOTATIONS",
    "بيدفليب_يدفريدير_ريبير_FILE_SIZE_IF_WRONG": "pyedflib.edfreader.REPAIR_FILE_SIZE_IF_WRONG",
    "بيدفليب_يدفوريتير_فيليتيب_BDF": "pyedflib.edfwriter.FILETYPE_BDF",
    "بيدفليب_يدفوريتير_فيليتيب_EDF": "pyedflib.edfwriter.FILETYPE_EDF",
    "بيدفليب_يدفوريتير_فيليتيب_بدفبلوس": "pyedflib.edfwriter.FILETYPE_BDFPLUS",
    "بيدفليب_يدفوريتير_فيليتيب_يدفبلوس": "pyedflib.edfwriter.FILETYPE_EDFPLUS",
}

IMPORT_MODULES = ['pyedflib', 'pyedflib.edfreader', 'pyedflib.edfwriter', 'pyedflib.highlevel']
IMPORT_CHECK = r"(?<![\w.])(?:pyedflib)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYEDFLIB_HELP = [
    "# pyedflib - مكتبة pyedflib للغة APL",
]

_PYEDFLIB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyedflib_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYEDFLIB_CONSTS:
        return PYEDFLIB_CONSTS[word]
    if word in PYEDFLIB_FUNCS:
        return PYEDFLIB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYEDFLIB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYEDFLIB_TOKEN.sub(_pyedflib_replace, text)
