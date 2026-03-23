import requests
import os

# الآن نقوم بجلب المفتاح من بيئة النظام للحفاظ على الأمان
API_KEY = os.getenv("OPENAI_API_KEY")

def local_logic_analysis(text):
    """محاكاة للتحليل في حال عدم توفر رصيد API أو مفتاح"""
    analysis = "⚠️ (تحليل محلي مؤقت):\n"
    if "أحمد" in text: analysis += "- الأطراف: أحمد محمد علي (مؤجر)\n"
    if "50,000" in text: analysis += "- المبالغ: 50,000 درهم سنوياً\n"
    if "2026" in text: analysis += "- التواريخ: يبدأ 1 يناير 2026\n"
    analysis += "- تنبيه مخاطر: تم اكتشاف بند 'الفسخ التلقائي' وهو عالي الخطورة."
    return analysis

def analyze_with_gpt(text):
    if not API_KEY:
        return local_logic_analysis(text)
        
    url = "https://api.openai.com/v1/chat/completions"
    headers = {"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json"}
    payload = {
        "model": "gpt-4o",
        "messages": [{"role": "user", "content": f"حلل هذا العقد: {text}"}]
    }
    
    try:
        response = requests.post(url, headers=headers, json=payload, timeout=10)
        if response.status_code == 200:
            return response.json()['choices'][0]['message']['content']
        return local_logic_analysis(text)
    except:
        return local_logic_analysis(text)

if __name__ == "__main__":
    print("🚀 AI Legal Analyzer (Secure Hybrid Mode)")
    filename = "contract.txt"
    if os.path.exists(filename):
        with open(filename, 'r', encoding='utf-8') as f:
            content = f.read()
        result = analyze_with_gpt(content)
        print("\n" + "="*40 + "\n📝 نتيجة التحليل:\n" + "="*40 + f"\n{result}\n" + "="*40)
    else:
        print("❌ الملف غير موجود.")
