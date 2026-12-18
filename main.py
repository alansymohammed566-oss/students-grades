import os  # استيراد وحدة نظام التشغيل للتحقق من وجود الملفات والمجلدات
import numpy as np  # استيراد مكتبة NumPy للعمليات الرياضية والمصفوفات العددية
import pandas as pd  # استيراد مكتبة Pandas لإدارة الجداول وتحليل البيانات (DataFrame)

# تعريف أسماء الأعمدة الخاصة بالمواد الدراسية لتسهيل الوصول إليها في أكثر من موضع
SUBJECT_COLS = [
    "Python",
    "Artificial Intelligence",
    "Database",
    "Data Structures",
    "Computer Skills",
]

# تعريف جميع أعمدة جدول الطلاب المطلوبة في القسم الأول
ALL_COLUMNS = [
    "Student_ID",
    "Student_Name",
    "Gender",
    "Age",
    "Department",
    *SUBJECT_COLS,
]


def read_int_in_range(prompt: str, min_val: int, max_val: int) -> int:
    """قراءة عدد صحيح ضمن مجال محدد والتحقق من عدم إدخال نص أو قيمة خارج المجال"""
    while True:  # تكرار السؤال حتى يدخل المستخدم قيمة صحيحة
        raw = input(prompt).strip()  # قراءة المدخل وإزالة المسافات الزائدة من الأطراف
        try:
            val = int(raw)  # تحويل النص إلى عدد صحيح
            if min_val <= val <= max_val:  # التحقق من أن القيمة تقع ضمن الحدود المطلوبة
                return val
            print(f"Warning: Value must be between {min_val} and {max_val}.")
        except ValueError:  # معالجة الخطأ إذا أدخل المستخدم حروفاً أو رموزاً غير صالحة
            print("Warning: Please enter a valid integer.")


def read_float_in_range(prompt: str, min_val: float, max_val: float) -> float:
    """قراءة درجة رقمية ضمن مجال محدد (مثل 0 إلى 100) مع تقريب لمنزلتين عشريتين"""
    while True:
        raw = input(prompt).strip()
        try:
            val = float(raw)  # تحويل الدرجة إلى عدد عشري
            if min_val <= val <= max_val:
                return round(val, 2)  # تقريب الدرجة إلى منزلتين عشريتين
            print(f"Warning: Score must be between {min_val} and {max_val}.")
        except ValueError:
            print("Warning: Please enter a valid numeric score.")


def read_non_empty(prompt: str) -> str:
    """قراءة نص غير فارغ مثل الاسم أو التخصص"""
    while True:
        val = input(prompt).strip()
        if val:  # التأكد من أن النص ليس فارغاً بعد إزالة المسافات
            return val
        print("Warning: This field is required and cannot be empty.")


def read_gender(prompt: str) -> str:
    """قراءة الجنس وتوحيد صيغته (Male / Female)"""
    while True:
        val = input(prompt).strip().lower()
        if val in ("m", "male"):
            return "Male"
        if val in ("f", "female"):
            return "Female"
        print("Warning: Please enter 'M'/'Male' or 'F'/'Female'.")


def collect_students_interactive(count: int = 20) -> pd.DataFrame:
    """القسم الأول: إدخال بيانات عدد محدد من الطلاب (افتراضياً 20 طالباً) تفاعلياً عبر البرنامج"""
    records = []  # قائمة لتجميع بيانات كل طالب كقاموس (dict)
    seen_ids = set()  # مجموعة لتتبع الأرقام الجامعية ومنع تكرارها

    print(f"\n=== Part 1: Enter Data for {count} Students ===")
    for i in range(1, count + 1):  # حلقة تكرار لعدد الطلاب المطلوب
        print(f"\n--- Student ({i} of {count}) ---")

        # التحقق من تفرد الرقم الجامعي
        while True:
            sid = read_int_in_range("Student ID (Student_ID): ", 1, 999999999)
            if sid not in seen_ids:
                seen_ids.add(sid)
                break
            print("Warning: This Student ID has already been entered. Enter a unique ID.")

        name = read_non_empty("Student Name (Student_Name): ")
        gender = read_gender("Gender (Male/Female): ")
        age = read_int_in_range("Age: ", 15, 70)
        dept = read_non_empty("Department: ")

        # إدخال درجات المواد الخمس
        py_score = read_float_in_range("Python Score (0-100): ", 0.0, 100.0)
        ai_score = read_float_in_range("Artificial Intelligence Score (0-100): ", 0.0, 100.0)
        db_score = read_float_in_range("Database Score (0-100): ", 0.0, 100.0)
        ds_score = read_float_in_range("Data Structures Score (0-100): ", 0.0, 100.0)
        cs_score = read_float_in_range("Computer Skills Score (0-100): ", 0.0, 100.0)

        # إضافة سجل الطالب إلى القائمة
        records.append({
            "Student_ID": sid,
            "Student_Name": name,
            "Gender": gender,
            "Age": age,
            "Department": dept,
            "Python": py_score,
            "Artificial Intelligence": ai_score,
            "Database": db_score,
            "Data Structures": ds_score,
            "Computer Skills": cs_score,
        })

    # إنشاء DataFrame من قائمة السجلات وإرجاعه
    return pd.DataFrame(records, columns=ALL_COLUMNS)


def generate_sample_students(count: int = 20) -> pd.DataFrame:
    """توليد بيانات واقعية لـ 20 طالباً لتسهيل الاختبار السريع أثناء التطوير"""
    rng = np.random.default_rng(seed=42)  # مولد أرقام عشوائية ببذرة ثابتة لضمان قابلية التكرار

    names = [
        "Ahmed Saleh", "Fatima Ali", "Mohammed Hassan", "Sara Abdullah",
        "Youssef Ibrahim", "abtsam Khalid", "Omar Tariq", "Mona Saeed",
        "Ali Mahmoud", "Huda Samir", "Khaled Nabil", "Layla Adel",
        "Ziad Waleed", "Reem Ashraf", "Mustafa Gamal", "Salma Hany",
        "Tamer Karim", "Amal Sherif", "Bilal Magdy", "Aya Rami",
    ][:count]

    departments = ["Information Technology", "Computer Science", "Artificial Intelligence", "Cybersecurity"]
    genders = ["Male", "Female"]

    # توليد مصفوفة درجات عشوائية بشكل (عدد الطلاب × عدد المواد) بين 42 و 98
    scores_matrix = np.round(rng.uniform(42.0, 98.0, size=(count, len(SUBJECT_COLS))), 1)

    records = []
    for idx in range(count):
        row = {
            "Student_ID": 202501001 + idx,
            "Student_Name": names[idx],
            "Gender": genders[idx % 2],
            "Age": int(rng.integers(19, 25)),
            "Department": departments[idx % len(departments)],
        }
        # ربط كل مادة بعمودها المقابل من مصفوفة NumPy
        for s_idx, col in enumerate(SUBJECT_COLS):
            row[col] = float(scores_matrix[idx, s_idx])
        records.append(row)

    return pd.DataFrame(records, columns=ALL_COLUMNS)


def process_with_numpy(df: pd.DataFrame) -> dict:
    """القسم الثاني: تنفيذ كافة العمليات الإحصائية والمصفوفية باستخدام NumPy"""
    print("\n" + "=" * 60)
    print("Part 2: Data Processing with NumPy")
    print("=" * 60)

    # 1. تحويل درجات الطلاب إلى مصفوفة NumPy ثنائية الأبعاد (الطلاب صفوف، المواد أعمدة)
    scores_arr = df[SUBJECT_COLS].to_numpy(dtype=float)
    print("\n1. Scores array shape (Students x Subjects):", scores_arr.shape)

    # 2. حساب مجموع درجات كل طالب (الجمع عبر المحور 1 أي عبر المواد لكل صف)
    student_totals = np.sum(scores_arr, axis=1)

    # 3. حساب المتوسط الحسابي لكل طالب
    student_means = np.mean(scores_arr, axis=1)

    # طباعة مجموع ومتوسط كل طالب
    print("\n2 & 3. Total and Average score per student:")
    for idx, row in df.iterrows():
        print(
            f"   - {row['Student_Name']} ({row['Student_ID']}): "
            f"Total = {student_totals[idx]:.2f} | Average = {student_means[idx]:.2f}"
        )

    # 4. استخراج أعلى درجة في كل مادة (الحد الأقصى عبر المحور 0 أي عبر الطلاب لكل عمود)
    max_per_subject = np.max(scores_arr, axis=0)

    # 5. استخراج أقل درجة في كل مادة
    min_per_subject = np.min(scores_arr, axis=0)

    # 6. حساب المتوسط الحسابي لجميع درجات كل مادة
    mean_per_subject = np.mean(scores_arr, axis=0)

    # 7. حساب الانحراف المعياري لكل مادة
    std_per_subject = np.std(scores_arr, axis=0, ddof=1)  # انحراف معياري للعينة

    print("\n4-7. Statistics per subject using NumPy:")
    for i, subj in enumerate(SUBJECT_COLS):
        print(
            f"   - {subj}: Max = {max_per_subject[i]:.2f} | "
            f"Min = {min_per_subject[i]:.2f} | "
            f"Mean = {mean_per_subject[i]:.2f} | "
            f"Std Dev = {std_per_subject[i]:.2f}"
        )

    # 8. استخراج الدرجات الأعلى من 90 والطلاب المرتبطين بها
    above_90_mask = scores_arr > 90.0
    above_90_values = scores_arr[above_90_mask]
    student_indices_above_90 = np.unique(np.where(above_90_mask)[0])
    students_above_90 = df.iloc[student_indices_above_90]["Student_Name"].tolist()
    print(f"\n8. Scores above 90 count: {len(above_90_values)} | Students: {students_above_90}")

    # 9. استخراج الدرجات الأقل من 50 والطلاب المرتبطين بها
    below_50_mask = scores_arr < 50.0
    below_50_values = scores_arr[below_50_mask]
    student_indices_below_50 = np.unique(np.where(below_50_mask)[0])
    students_below_50 = df.iloc[student_indices_below_50]["Student_Name"].tolist()
    print(f"\n9. Scores below 50 count: {len(below_50_values)} | Students: {students_below_50}")

    # 10. ترتيب الدرجات تصاعدياً وتنازلياً (على مستوى المصفوفة المسطحة ولكل مادة)
    flat_sorted_asc = np.sort(scores_arr, axis=None)  # ترتيب تصاعدي لجميع الدرجات
    flat_sorted_desc = flat_sorted_asc[::-1]  # عكس الترتيب ليصبح تنازلياً
    sorted_per_subject_asc = np.sort(scores_arr, axis=0)  # ترتيب تصاعدي داخل كل مادة
    sorted_per_subject_desc = sorted_per_subject_asc[::-1]  # ترتيب تنازلي داخل كل مادة

    print("\n10. Sorted scores:")
    print("   - Lowest 5 scores (ascending):", np.round(flat_sorted_asc[:5], 2))
    print("   - Highest 5 scores (descending):", np.round(flat_sorted_desc[:5], 2))

    return {
        "scores_arr": scores_arr,
        "student_totals": np.round(student_totals, 2),
        "student_means": np.round(student_means, 2),
        "max_per_subject": np.round(max_per_subject, 2),
        "min_per_subject": np.round(min_per_subject, 2),
        "mean_per_subject": np.round(mean_per_subject, 2),
        "std_per_subject": np.round(std_per_subject, 2),
        "sorted_per_subject_asc": sorted_per_subject_asc,
        "sorted_per_subject_desc": sorted_per_subject_desc,
    }


def analyze_with_pandas(df: pd.DataFrame, np_stats: dict) -> pd.DataFrame:
    """القسم الثالث: تحليل البيانات باستخدام Pandas وإضافة أعمدة المجموع والمعدل والحالة"""
    print("\n" + "=" * 60)
    print("Part 3: Data Analysis with Pandas")
    print("=" * 60)

    # العمل على نسخة لحفظ الأعمدة التحليلية دون إفساد البيانات الخام
    work_df = df.copy()
    work_df["Total"] = np_stats["student_totals"]
    work_df["Average"] = np_stats["student_means"]

    # تحديد حالة الطالب بناءً على المعدل (50 فأكثر ناجح، أقل من 50 راسب)
    work_df["Status"] = np.where(work_df["Average"] >= 50.0, "Pass", "Fail")

    # 1 & 2. عرض جميع بيانات الطلاب
    print("\n1 & 2. All student records (DataFrame):")
    print(work_df.to_string(index=False))

    # 3. عرض أول خمسة طلاب باستخدام head()
    print("\n3. First 5 students using head(5):")
    print(work_df.head(5).to_string(index=False))

    # 4. عرض آخر خمسة طلاب باستخدام tail()
    print("\n4. Last 5 students using tail(5):")
    print(work_df.tail(5).to_string(index=False))

    # 5. استخراج أسماء الطلاب فقط
    print("\n5. Student names only:")
    print(work_df["Student_Name"].tolist())

    # 6. البحث عن طالب باستخدام رقمه الجامعي
    sample_id = int(work_df["Student_ID"].iloc[0])
    found = work_df.loc[work_df["Student_ID"] == sample_id]
    print(f"\n6. Search student by ID ({sample_id}):")
    print(found.to_string(index=False))

    # 7. استخراج الطلاب الذين حصلوا على معدل أكبر من 85
    above_85 = work_df[work_df["Average"] > 85.0]
    print("\n7. Students with average above 85:")
    print(above_85[["Student_ID", "Student_Name", "Department", "Average"]].to_string(index=False))

    # 8. استخراج الطلاب الراسبين
    failed_students = work_df[work_df["Average"] < 50.0]
    print("\n8. Failed students (Average below 50):")
    print(failed_students[["Student_ID", "Student_Name", "Department", "Average", "Status"]].to_string(index=False))

    # 9. ترتيب الطلاب تنازلياً حسب المعدل
    sorted_by_avg = work_df.sort_values(by="Average", ascending=False)
    print("\n9. Students sorted descending by Average:")
    print(sorted_by_avg[["Student_ID", "Student_Name", "Department", "Average"]].to_string(index=False))

    # 10. حساب عدد الطلاب في كل تخصص
    dept_counts = work_df["Department"].value_counts()
    print("\n10. Student count per department:")
    print(dept_counts.to_string())

    # 11. حساب متوسط درجات كل مادة
    subject_means = work_df[SUBJECT_COLS].mean().round(2)
    print("\n11. Average score per subject:")
    print(subject_means.to_string())

    # 12. تحديد الطالب صاحب أعلى معدل
    top_student = work_df.loc[work_df["Average"].idxmax()]
    print(f"\n12. Top student by average: {top_student['Student_Name']} (Average: {top_student['Average']})")

    # 13. تحديد الطالب صاحب أقل معدل
    lowest_student = work_df.loc[work_df["Average"].idxmin()]
    print(f"\n13. Lowest student by average: {lowest_student['Student_Name']} (Average: {lowest_student['Average']})")

    # 14. استخدام describe() لاستخراج الإحصائيات الوصفية
    print("\n14. Descriptive statistics using describe():")
    print(work_df[SUBJECT_COLS + ["Total", "Average"]].describe().round(2).to_string())

    return work_df


def generate_reports(work_df: pd.DataFrame) -> str:
    """القسم الرابع: إنشاء التقارير السبعة المطلوبة وتنسيقها كنص شامل"""
    lines = []
    lines.append("=" * 70)
    lines.append("Academic Reports - Student Performance System")
    lines.append("=" * 70)

    # 1. تقرير شامل يحتوي على بيانات جميع الطلاب
    lines.append("\n[1] Comprehensive Report (All Students):")
    lines.append(work_df.to_string(index=False))

    # 2. تقرير الطلاب المتفوقين (90 درجة فأكثر)
    honors_df = work_df[(work_df["Average"] >= 90.0) | (work_df[SUBJECT_COLS].ge(90.0).any(axis=1))]
    lines.append("\n[2] Honor Students Report (90 and above):")
    lines.append(
        honors_df[["Student_ID", "Student_Name", "Department", "Average"]].to_string(index=False)
        if not honors_df.empty
        else "No students meet this criterion."
    )

    # 3. تقرير الطلاب الناجحين (50 درجة فأكثر)
    passed_df = work_df[work_df["Average"] >= 50.0]
    lines.append("\n[3] Passed Students Report (Average 50 and above):")
    lines.append(
        passed_df[["Student_ID", "Student_Name", "Department", "Average", "Status"]].to_string(index=False)
        if not passed_df.empty
        else "No passed students."
    )

    # 4. تقرير الطلاب الراسبين (أقل من 50)
    failed_df = work_df[work_df["Average"] < 50.0]
    lines.append("\n[4] Failed Students Report (Average below 50):")
    lines.append(
        failed_df[["Student_ID", "Student_Name", "Department", "Average", "Status"]].to_string(index=False)
        if not failed_df.empty
        else "No failed students."
    )

    # 5. تقرير ترتيب الطلاب حسب المعدل
    ranked_df = work_df.sort_values(by="Average", ascending=False).copy()
    ranked_df.insert(0, "Rank", range(1, len(ranked_df) + 1))
    lines.append("\n[5] Students Ranking Report (Descending by Average):")
    lines.append(ranked_df[["Rank", "Student_ID", "Student_Name", "Department", "Average"]].to_string(index=False))

    # 6. تقرير المواد (أعلى وأقل ومتوسط درجة لكل مادة)
    subj_report = pd.DataFrame({
        "Subject": SUBJECT_COLS,
        "Max_Score": work_df[SUBJECT_COLS].max().values,
        "Min_Score": work_df[SUBJECT_COLS].min().values,
        "Mean_Score": work_df[SUBJECT_COLS].mean().round(2).values,
    })
    lines.append("\n[6] Subjects Report (Max, Min, and Mean Score):")
    lines.append(subj_report.to_string(index=False))

    # 7. تقرير عدد الطلاب في كل تخصص
    dept_report = work_df["Department"].value_counts().reset_index()
    dept_report.columns = ["Department", "Student_Count"]
    lines.append("\n[7] Students Count per Department Report:")
    lines.append(dept_report.to_string(index=False))

    report_text = "\n".join(lines)
    print("\n" + "=" * 60)
    print("Part 4: Academic Reports")
    print("=" * 60)
    print(report_text)
    return report_text


def handle_csv_operations(raw_df: pd.DataFrame, work_df: pd.DataFrame) -> None:
    """القسم الخامس: حفظ وقراءة وتعديل ملف students.csv وإنشاء students_report.csv"""
    print("\n" + "=" * 60)
    print("Part 5: CSV File Operations")
    print("=" * 60)

    students_csv = "students.csv"
    report_csv = "students_report.csv"

    # 1. حفظ جميع بيانات الطلاب في ملف students.csv
    raw_df.to_csv(students_csv, index=False, encoding="utf-8-sig")
    print(f"\n1. Saved all student data to: {students_csv}")

    # 2 & 3. قراءة البيانات من الملف باستخدام Pandas وعرضها
    loaded_df = pd.read_csv(students_csv, encoding="utf-8-sig")
    print(f"\n2 & 3. Loaded data from {students_csv} (first 5 rows):")
    print(loaded_df.head(5).to_string(index=False))

    # 4. تعديل درجة أحد الطلاب (مثال: تعديل درجة Python للطالب الأول)
    target_id = int(loaded_df.loc[0, "Student_ID"])
    old_score = float(loaded_df.loc[0, "Python"])
    new_score = min(100.0, round(old_score + 5.0, 2))
    loaded_df.loc[loaded_df["Student_ID"] == target_id, "Python"] = new_score
    print(f"\n4. Updated Python score for Student ID ({target_id}) from {old_score} to {new_score}.")

    # 5. حفظ التعديلات في الملف مرة أخرى
    loaded_df.to_csv(students_csv, index=False, encoding="utf-8-sig")
    print(f"5. Saved updated data back to {students_csv}.")

    # 6. إنشاء ملف students_report.csv يحتوي على النتائج النهائية
    final_report_df = work_df.sort_values(by="Average", ascending=False).copy()
    final_report_df.to_csv(report_csv, index=False, encoding="utf-8-sig")
    print(f"6. Generated final report file: {report_csv}")


def main() -> None:
    """نقطة الدخول الرئيسية لتشغيل النظام بالكامل"""
    print("Student Data Management & Academic Performance System (NumPy & Pandas)")
    print("Select how to enter data for 20 students:")
    print("1 - Interactive manual input ")
    print("2 - Generate sample data for 20 students (for quick testing)")

    choice = input("Enter your choice (1 or 2): ").strip()
    if choice == "1":
        students_df = collect_students_interactive(count=20)
    else:
        students_df = generate_sample_students(count=20)

    # تنفيذ القسم الثاني: المعالجة باستخدام NumPy
    np_stats = process_with_numpy(students_df)

    # تنفيذ القسم الثالث: التحليل باستخدام Pandas
    analyzed_df = analyze_with_pandas(students_df, np_stats)

    # تنفيذ القسم الرابع: إنشاء التقارير السبعة
    generate_reports(analyzed_df)

    # تنفيذ القسم الخامس: عمليات ملفات CSV
    handle_csv_operations(students_df, analyzed_df)ة

    print(f"\nAll stages completed successfully in directory: {os.path.abspath('.')}")


if __name__ == "__main__":
    main()