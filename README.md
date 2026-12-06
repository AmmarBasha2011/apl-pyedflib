# مكتبة pyedflib للغة APL

مكتبة pyedflib للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pyedflib`.

## التثبيت

```
عمار مكتبة تحميل pyedflib
```

أو من داخل مشروعك:

```apl
استورد pyedflib
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pyedflib`، فلازم تكون متسطبة:

```
pip install pyEDFlib
```

## الكلمات اللي بتضيفها

**113 عنصراً عربياً** (الدوال: 93، الثوابت: 20).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيدفليب_هيغليفيل_أسقط_تشانيلس` | `pyedflib.highlevel.drop_channels` | دالة |
| `بيدفليب_هيغليفيل_اقرأ_يدف` | `pyedflib.highlevel.read_edf` | دالة |
| `بيدفليب_هيغليفيل_اقرأ_يدف_هيدير` | `pyedflib.highlevel.read_edf_header` | دالة |
| `بيدفليب_هيغليفيل_اكتب_يدف` | `pyedflib.highlevel.write_edf` | دالة |
| `بيدفليب_هيغليفيل_اكتب_يدف_كويك` | `pyedflib.highlevel.write_edf_quick` | دالة |
| `بيدفليب_هيغليفيل_انونيميز_يدف` | `pyedflib.highlevel.anonymize_edf` | دالة |
| `بيدفليب_هيغليفيل_تشانج_بولاريتي` | `pyedflib.highlevel.change_polarity` | دالة |
| `بيدفليب_هيغليفيل_تقدم` | `pyedflib.highlevel.tqdm` | دالة |
| `بيدفليب_هيغليفيل_ديج_2_فيس` | `pyedflib.highlevel.dig2phys` | دالة |
| `بيدفليب_هيغليفيل_رينام_تشانيلس` | `pyedflib.highlevel.rename_channels` | دالة |
| `بيدفليب_هيغليفيل_فيس_2_ديج` | `pyedflib.highlevel.phys2dig` | دالة |
| `بيدفليب_هيغليفيل_كروب_يدف` | `pyedflib.highlevel.crop_edf` | دالة |
| `بيدفليب_هيغليفيل_كومبار_يدف` | `pyedflib.highlevel.compare_edf` | دالة |
| `بيدفليب_هيغليفيل_ماك_سيجنال_هيدير` | `pyedflib.highlevel.make_signal_header` | دالة |
| `بيدفليب_هيغليفيل_ماك_سيجنال_هيديرس` | `pyedflib.highlevel.make_signal_headers` | دالة |
| `بيدفليب_هيغليفيل_ماك_هيدير` | `pyedflib.highlevel.make_header` | دالة |
| `بيدفليب_يدفريدير_يدف_ريدير` | `pyedflib.edfreader.EdfReader` | دالة |
| `بيدفليب_يدفريدير_يدف_ريدير_أغلق` | `pyedflib.edfreader.EdfReader.close` | دالة |
| `بيدفليب_يدفريدير_يدف_ريدير_اقرأ_انوتاتيونس` | `pyedflib.edfreader.EdfReader.readAnnotations` | دالة |
| `بيدفليب_يدفريدير_يدف_ريدير_اقرأ_سيجنال` | `pyedflib.edfreader.EdfReader.readSignal` | دالة |
| `بيدفليب_يدفريدير_يدف_ريدير_جلب_N_سامبليس` | `pyedflib.edfreader.EdfReader.getNSamples` | دالة |
| `بيدفليب_يدفريدير_يدف_ريدير_جلب_ادمينكود` | `pyedflib.edfreader.EdfReader.getAdmincode` | دالة |
| `بيدفليب_يدفريدير_يدف_ريدير_جلب_باتينت_اديتيونال` | `pyedflib.edfreader.EdfReader.getPatientAdditional` | دالة |
| `بيدفليب_يدفريدير_يدف_ريدير_جلب_باتينت_اسم` | `pyedflib.edfreader.EdfReader.getPatientName` | دالة |
| `بيدفليب_يدفريدير_يدف_ريدير_جلب_باتينت_كود` | `pyedflib.edfreader.EdfReader.getPatientCode` | دالة |
| `بيدفليب_يدفريدير_يدف_ريدير_جلب_بريفيلتير` | `pyedflib.edfreader.EdfReader.getPrefilter` | دالة |
| `بيدفليب_يدفريدير_يدف_ريدير_جلب_بيرثدات` | `pyedflib.edfreader.EdfReader.getBirthdate` | دالة |
| `بيدفليب_يدفريدير_يدف_ريدير_جلب_ترانسدوسير` | `pyedflib.edfreader.EdfReader.getTransducer` | دالة |
| `بيدفليب_يدفريدير_يدف_ريدير_جلب_تيتشنيسيان` | `pyedflib.edfreader.EdfReader.getTechnician` | دالة |
| `بيدفليب_يدفريدير_يدف_ريدير_جلب_جيندير` | `pyedflib.edfreader.EdfReader.getGender` | دالة |
| `بيدفليب_يدفريدير_يدف_ريدير_جلب_ديجيتال_ماكسيموم` | `pyedflib.edfreader.EdfReader.getDigitalMaximum` | دالة |
| `بيدفليب_يدفريدير_يدف_ريدير_جلب_ديجيتال_مينيموم` | `pyedflib.edfreader.EdfReader.getDigitalMinimum` | دالة |
| `بيدفليب_يدفريدير_يدف_ريدير_جلب_ريكوردينج_اديتيونال` | `pyedflib.edfreader.EdfReader.getRecordingAdditional` | دالة |
| `بيدفليب_يدفريدير_يدف_ريدير_جلب_ستارتداتيتيم` | `pyedflib.edfreader.EdfReader.getStartdatetime` | دالة |
| `بيدفليب_يدفريدير_يدف_ريدير_جلب_سيجنال_لابيلس` | `pyedflib.edfreader.EdfReader.getSignalLabels` | دالة |
| `بيدفليب_يدفريدير_يدف_ريدير_جلب_سيجنال_هيدير` | `pyedflib.edfreader.EdfReader.getSignalHeader` | دالة |
| `بيدفليب_يدفريدير_يدف_ريدير_جلب_سيجنال_هيديرس` | `pyedflib.edfreader.EdfReader.getSignalHeaders` | دالة |
| `بيدفليب_يدفريدير_يدف_ريدير_جلب_سيكس` | `pyedflib.edfreader.EdfReader.getSex` | دالة |
| `بيدفليب_يدفريدير_يدف_ريدير_جلب_عينة_فريكوينسي` | `pyedflib.edfreader.EdfReader.getSampleFrequency` | دالة |
| `بيدفليب_يدفريدير_يدف_ريدير_جلب_عينة_فريكوينسيس` | `pyedflib.edfreader.EdfReader.getSampleFrequencies` | دالة |
| `بيدفليب_يدفريدير_يدف_ريدير_جلب_فيسيكال_ديمينسيون` | `pyedflib.edfreader.EdfReader.getPhysicalDimension` | دالة |
| `بيدفليب_يدفريدير_يدف_ريدير_جلب_فيسيكال_ماكسيموم` | `pyedflib.edfreader.EdfReader.getPhysicalMaximum` | دالة |
| `بيدفليب_يدفريدير_يدف_ريدير_جلب_فيسيكال_مينيموم` | `pyedflib.edfreader.EdfReader.getPhysicalMinimum` | دالة |
| `بيدفليب_يدفريدير_يدف_ريدير_جلب_لابيل` | `pyedflib.edfreader.EdfReader.getLabel` | دالة |
| `بيدفليب_يدفريدير_يدف_ريدير_جلب_ملف_دوراتيون` | `pyedflib.edfreader.EdfReader.getFileDuration` | دالة |
| `بيدفليب_يدفريدير_يدف_ريدير_جلب_هيدير` | `pyedflib.edfreader.EdfReader.getHeader` | دالة |
| `بيدفليب_يدفريدير_يدف_ريدير_جلب_يكويبمينت` | `pyedflib.edfreader.EdfReader.getEquipment` | دالة |
| `بيدفليب_يدفريدير_يدف_ريدير_ملف_معلومات` | `pyedflib.edfreader.EdfReader.file_info` | دالة |
| `بيدفليب_يدفريدير_يدف_ريدير_ملف_معلومات_لونج` | `pyedflib.edfreader.EdfReader.file_info_long` | دالة |
| `بيدفليب_يدفوريتير_تشانيل_دويس_نوت_يكسيست` | `pyedflib.edfwriter.ChannelDoesNotExist` | دالة |
| `بيدفليب_يدفوريتير_تشيك_سيجنال_هيدير_كوريكت` | `pyedflib.edfwriter.check_signal_header_correct` | دالة |
| `بيدفليب_يدفوريتير_تشيك_هل_اسي` | `pyedflib.edfwriter.check_is_ascii` | دالة |
| `بيدفليب_يدفوريتير_جيندير_2_صحيح` | `pyedflib.edfwriter.gender2int` | دالة |
| `بيدفليب_يدفوريتير_دو` | `pyedflib.edfwriter.du` | دالة |
| `بيدفليب_يدفوريتير_سيكس_2_صحيح` | `pyedflib.edfwriter.sex2int` | دالة |
| `بيدفليب_يدفوريتير_ورونج_ينبوت_حجم` | `pyedflib.edfwriter.WrongInputSize` | دالة |
| `بيدفليب_يدفوريتير_يدف_وريتير` | `pyedflib.edfwriter.EdfWriter` | دالة |
| `بيدفليب_يدفوريتير_يدف_وريتير_أغلق` | `pyedflib.edfwriter.EdfWriter.close` | دالة |
| `بيدفليب_يدفوريتير_يدف_وريتير_اكتب_انوتاتيون` | `pyedflib.edfwriter.EdfWriter.writeAnnotation` | دالة |
| `بيدفليب_يدفوريتير_يدف_وريتير_اكتب_ديجيتال_سامبليس` | `pyedflib.edfwriter.EdfWriter.writeDigitalSamples` | دالة |
| `بيدفليب_يدفوريتير_يدف_وريتير_اكتب_ديجيتال_شورت_سامبليس` | `pyedflib.edfwriter.EdfWriter.writeDigitalShortSamples` | دالة |
| `بيدفليب_يدفوريتير_يدف_وريتير_اكتب_سامبليس` | `pyedflib.edfwriter.EdfWriter.writeSamples` | دالة |
| `بيدفليب_يدفوريتير_يدف_وريتير_اكتب_فيسيكال_سامبليس` | `pyedflib.edfwriter.EdfWriter.writePhysicalSamples` | دالة |
| `بيدفليب_يدفوريتير_يدف_وريتير_بلوك_اكتب_ديجيتال_سامبليس` | `pyedflib.edfwriter.EdfWriter.blockWriteDigitalSamples` | دالة |
| `بيدفليب_يدفوريتير_يدف_وريتير_بلوك_اكتب_ديجيتال_شورت_سامبليس` | `pyedflib.edfwriter.EdfWriter.blockWriteDigitalShortSamples` | دالة |
| `بيدفليب_يدفوريتير_يدف_وريتير_بلوك_اكتب_فيسيكال_سامبليس` | `pyedflib.edfwriter.EdfWriter.blockWritePhysicalSamples` | دالة |
| `بيدفليب_يدفوريتير_يدف_وريتير_جلب_سمب_بير_ريكورد` | `pyedflib.edfwriter.EdfWriter.get_smp_per_record` | دالة |
| `بيدفليب_يدفوريتير_يدف_وريتير_حدّث_هيدير` | `pyedflib.edfwriter.EdfWriter.update_header` | دالة |
| `بيدفليب_يدفوريتير_يدف_وريتير_ضبط_ادمينكود` | `pyedflib.edfwriter.EdfWriter.setAdmincode` | دالة |
| `بيدفليب_يدفوريتير_يدف_وريتير_ضبط_باتينت_اديتيونال` | `pyedflib.edfwriter.EdfWriter.setPatientAdditional` | دالة |
| `بيدفليب_يدفوريتير_يدف_وريتير_ضبط_باتينت_اسم` | `pyedflib.edfwriter.EdfWriter.setPatientName` | دالة |
| `بيدفليب_يدفوريتير_يدف_وريتير_ضبط_باتينت_كود` | `pyedflib.edfwriter.EdfWriter.setPatientCode` | دالة |
| `بيدفليب_يدفوريتير_يدف_وريتير_ضبط_بريفيلتير` | `pyedflib.edfwriter.EdfWriter.setPrefilter` | دالة |
| `بيدفليب_يدفوريتير_يدف_وريتير_ضبط_بيرثدات` | `pyedflib.edfwriter.EdfWriter.setBirthdate` | دالة |
| `بيدفليب_يدفوريتير_يدف_وريتير_ضبط_ترانسدوسير` | `pyedflib.edfwriter.EdfWriter.setTransducer` | دالة |
| `بيدفليب_يدفوريتير_يدف_وريتير_ضبط_تيتشنيسيان` | `pyedflib.edfwriter.EdfWriter.setTechnician` | دالة |
| `بيدفليب_يدفوريتير_يدف_وريتير_ضبط_جيندير` | `pyedflib.edfwriter.EdfWriter.setGender` | دالة |
| `بيدفليب_يدفوريتير_يدف_وريتير_ضبط_داتاريكورد_دوراتيون` | `pyedflib.edfwriter.EdfWriter.setDatarecordDuration` | دالة |
| `بيدفليب_يدفوريتير_يدف_وريتير_ضبط_ديجيتال_ماكسيموم` | `pyedflib.edfwriter.EdfWriter.setDigitalMaximum` | دالة |
| `بيدفليب_يدفوريتير_يدف_وريتير_ضبط_ديجيتال_مينيموم` | `pyedflib.edfwriter.EdfWriter.setDigitalMinimum` | دالة |
| `بيدفليب_يدفوريتير_يدف_وريتير_ضبط_رقم_من_انوتاتيون_سيجنالس` | `pyedflib.edfwriter.EdfWriter.set_number_of_annotation_signals` | دالة |
| `بيدفليب_يدفوريتير_يدف_وريتير_ضبط_ريكوردينج_اديتيونال` | `pyedflib.edfwriter.EdfWriter.setRecordingAdditional` | دالة |
| `بيدفليب_يدفوريتير_يدف_وريتير_ضبط_سامبليفريكوينسي` | `pyedflib.edfwriter.EdfWriter.setSamplefrequency` | دالة |
| `بيدفليب_يدفوريتير_يدف_وريتير_ضبط_ستارتداتيتيم` | `pyedflib.edfwriter.EdfWriter.setStartdatetime` | دالة |
| `بيدفليب_يدفوريتير_يدف_وريتير_ضبط_سيجنال_هيدير` | `pyedflib.edfwriter.EdfWriter.setSignalHeader` | دالة |
| `بيدفليب_يدفوريتير_يدف_وريتير_ضبط_سيجنال_هيديرس` | `pyedflib.edfwriter.EdfWriter.setSignalHeaders` | دالة |
| `بيدفليب_يدفوريتير_يدف_وريتير_ضبط_سيكس` | `pyedflib.edfwriter.EdfWriter.setSex` | دالة |
| `بيدفليب_يدفوريتير_يدف_وريتير_ضبط_فيسيكال_ديمينسيون` | `pyedflib.edfwriter.EdfWriter.setPhysicalDimension` | دالة |
| `بيدفليب_يدفوريتير_يدف_وريتير_ضبط_فيسيكال_ماكسيموم` | `pyedflib.edfwriter.EdfWriter.setPhysicalMaximum` | دالة |
| `بيدفليب_يدفوريتير_يدف_وريتير_ضبط_فيسيكال_مينيموم` | `pyedflib.edfwriter.EdfWriter.setPhysicalMinimum` | دالة |
| `بيدفليب_يدفوريتير_يدف_وريتير_ضبط_لابيل` | `pyedflib.edfwriter.EdfWriter.setLabel` | دالة |
| `بيدفليب_يدفوريتير_يدف_وريتير_ضبط_هيدير` | `pyedflib.edfwriter.EdfWriter.setHeader` | دالة |
| `بيدفليب_يدفوريتير_يدف_وريتير_ضبط_يكويبمينت` | `pyedflib.edfwriter.EdfWriter.setEquipment` | دالة |
| `بيدفليب_CHECK_FILE_SIZE` | `pyedflib.CHECK_FILE_SIZE` | ثابت |
| `بيدفليب_DO_NOT_CHECK_FILE_SIZE` | `pyedflib.DO_NOT_CHECK_FILE_SIZE` | ثابت |
| `بيدفليب_DO_NOT_READ_انوتاتيونس` | `pyedflib.DO_NOT_READ_ANNOTATIONS` | ثابت |
| `بيدفليب_READ_ALL_انوتاتيونس` | `pyedflib.READ_ALL_ANNOTATIONS` | ثابت |
| `بيدفليب_READ_انوتاتيونس` | `pyedflib.READ_ANNOTATIONS` | ثابت |
| `بيدفليب_ريبير_FILE_SIZE_IF_WRONG` | `pyedflib.REPAIR_FILE_SIZE_IF_WRONG` | ثابت |
| `بيدفليب_فيليتيب_BDF` | `pyedflib.FILETYPE_BDF` | ثابت |
| `بيدفليب_فيليتيب_EDF` | `pyedflib.FILETYPE_EDF` | ثابت |
| `بيدفليب_فيليتيب_بدفبلوس` | `pyedflib.FILETYPE_BDFPLUS` | ثابت |
| `بيدفليب_فيليتيب_يدفبلوس` | `pyedflib.FILETYPE_EDFPLUS` | ثابت |
| `بيدفليب_يدفريدير_CHECK_FILE_SIZE` | `pyedflib.edfreader.CHECK_FILE_SIZE` | ثابت |
| `بيدفليب_يدفريدير_DO_NOT_CHECK_FILE_SIZE` | `pyedflib.edfreader.DO_NOT_CHECK_FILE_SIZE` | ثابت |
| `بيدفليب_يدفريدير_DO_NOT_READ_انوتاتيونس` | `pyedflib.edfreader.DO_NOT_READ_ANNOTATIONS` | ثابت |
| `بيدفليب_يدفريدير_READ_ALL_انوتاتيونس` | `pyedflib.edfreader.READ_ALL_ANNOTATIONS` | ثابت |
| `بيدفليب_يدفريدير_READ_انوتاتيونس` | `pyedflib.edfreader.READ_ANNOTATIONS` | ثابت |
| `بيدفليب_يدفريدير_ريبير_FILE_SIZE_IF_WRONG` | `pyedflib.edfreader.REPAIR_FILE_SIZE_IF_WRONG` | ثابت |
| `بيدفليب_يدفوريتير_فيليتيب_BDF` | `pyedflib.edfwriter.FILETYPE_BDF` | ثابت |
| `بيدفليب_يدفوريتير_فيليتيب_EDF` | `pyedflib.edfwriter.FILETYPE_EDF` | ثابت |
| `بيدفليب_يدفوريتير_فيليتيب_بدفبلوس` | `pyedflib.edfwriter.FILETYPE_BDFPLUS` | ثابت |
| `بيدفليب_يدفوريتير_فيليتيب_يدفبلوس` | `pyedflib.edfwriter.FILETYPE_EDFPLUS` | ثابت |
