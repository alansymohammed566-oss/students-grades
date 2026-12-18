import numpy as np  # للتعامل مع المصفوفات والعمليات العددية
import pandas as pd  # لقراءة ملف CSV وتجهيز الجدول
from sklearn.model_selection import train_test_split  # لتقسيم البيانات إلى تدريب واختبار
from sklearn.preprocessing import StandardScaler  # لتوحيد مقياس الأرقام (Feature Scaling)
from sklearn.linear_model import LogisticRegression  # خوارزمية تصنيف ثنائي (نجاح / رسوب)
from sklearn.metrics import accuracy_score, classification_report  # لتقييم دقة النموذج

# 1. قراءة البيانات الناتجة من المشروع
df = pd.read_csv("students_report.csv", encoding="utf-8-sig")

# 2. تحديد الميزات (Features - X) والهدف (Target - y)
# نستخدم درجات المواد والعمر كمدخلات يتعلم منها النموذج (نستبعد Average و Total حتى لا تكون الإجابة مكشوفة مباشرة)
feature_cols = [
    "Age",
    "Python",
    "Artificial Intelligence",
    "Database",
    "Data Structures",
    "Computer Skills",
]

# تحويل النصوص في عمود Status إلى أرقام يفهمها النموذج: Pass = 1 و Fail = 0
df["Target"] = np.where(df["Status"] == "Pass", 1, 0)

# تحويل الأعمدة الفئوية (Gender, Department) إلى أعمدة رقمية (One-Hot Encoding)
X_encoded = pd.get_dummies(df[feature_cols + ["Gender", "Department"]], drop_first=True)
y = df["Target"].to_numpy()  # مصفوفة الهدف بصيغة NumPy

# التأكد من وجود فئتين على الأقل (ناجح وراسب) في البيانات قبل التدريب
if len(np.unique(y)) < 2:
    print("Note: The dataset currently contains only one class (all Pass or all Fail).")
    print("Ensure your 20 students include both passing and failing cases to train a classifier.")
else:
    # 3. تقسيم البيانات: 75% للتدريب و 25% للاختبار
    X_train, X_test, y_train, y_test = train_test_split(
        X_encoded, y, test_size=0.25, random_state=42, stratify=y
    )

    # 4. توحيد مقياس القيم (Standardization) لتحسين استقرار وسرعة التعلم
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)

    # 5. إنشاء وتدريب نموذج تعلم الآلة (Logistic Regression)
    model = LogisticRegression(random_state=42)
    model.fit(X_train_scaled, y_train)

    # 6. التنبؤ على بيانات الاختبار وحساب الدقة
    y_pred = model.predict(X_test_scaled)
    acc = accuracy_score(y_test, y_pred)

    print("=== Machine Learning Model Evaluation ===")
    print(f"Model Accuracy: {acc * 100:.2f}%")
    print("\nClassification Report:")
    print(classification_report(y_test, y_pred, target_names=["Fail (0)", "Pass (1)"], zero_division=0))

    # 7. تجربة التنبؤ على طالب جديد غير موجود في الجدول
    new_student = pd.DataFrame([{
        "Age": 21,
        "Python": 78.0,
        "Artificial Intelligence": 82.0,
        "Database": 74.0,
        "Data Structures": 69.0,
        "Computer Skills": 85.0,
        "Gender": "Male",
        "Department": "Information Technology",
    }])

    # تطبيق نفس خطوات الترميز ومطابقة الأعمدة تماماً مع بيانات التدريب
    new_student_encoded = pd.get_dummies(new_student).reindex(columns=X_encoded.columns, fill_value=0)
    new_student_scaled = scaler.transform(new_student_encoded)

    prediction = model.predict(new_student_scaled)[0]
    probability = model.predict_proba(new_student_scaled)[0][1]

    result_label = "Pass" if prediction == 1 else "Fail"
    print(f"New Student Prediction: {result_label} (Pass Probability: {probability * 100:.2f}%)")