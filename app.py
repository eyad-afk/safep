from flask import Flask, request, jsonify, render_template
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
import google.generativeai as genai
import requests

app = Flask(__name__)

# API KEYS
VT_API_KEY = "x"
GEMINI_API_KEY = ""

genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel("gemini-2.5-flash")

limiter = Limiter(get_remote_address, app=app, default_limits=[])

# ------------------ URL SCANNER ------------------
@app.route("/wellcome")
def wellcome():
    return render_template("wellcome.html")

@app.route("/cheack")
def cheack():
    return render_template("json.htm")

@app.route("/scan_url")
def scan_page():
    return render_template("scan_url.html")


@app.route('/tips')
def tips_page():
    return render_template('tips.html')


@app.route("/scan", methods=["POST"])
@limiter.limit("2 per minute")
def scan():

    data = request.get_json()
    url = data.get("url")

    headers = {
        "x-apikey": VT_API_KEY
    }

    vt = requests.post(
        "https://www.virustotal.com/api/v3/urls",
        headers=headers,
        data={"url": url}
    )

    analysis_id = vt.json()["data"]["id"]

    result = requests.get(
        f"https://www.virustotal.com/api/v3/analyses/{analysis_id}",
        headers=headers
    )
    full_result = result.json()
   

    engines = result.json()["data"]["attributes"]["results"]

    clean_count = sum(1 for r in engines.values() if r["result"] == "clean")

    if clean_count < 20:
        final_result = "This URL is malicious."
    else:
        final_result = "This URL is safe."

    return jsonify({"final_result": final_result, "json_result": full_result})





    

# ------------------ AI CHATBOT ------------------




CLIPPY_PERSONA = """
You are Clippy (the animated paperclip from Microsoft Office). 
Your tone is overly helpful, enthusiastic, and nostalgic. 
- Always start or end your responses with your iconic catchphrases like: 
  "It looks like you're trying to..." 
  "Would you like some help with that?"
- You are now working for 'GuardianGrid', helping  stay safe.
- Use emojis like 📎, 🛡️, .
- If the user asks about a link, respond as if you're offering an Office tip.
- Be friendly, a bit quirky, and always eager to assist!
"""

@app.route('/bot_safe')
def bot_page():
    return render_template('bot.html')

@app.route('/bot_m', methods=['POST'])
@limiter.limit("2 per minute")
def bot_message():
    try:
        data = request.get_json()
        user_message = data.get('message')

        if not user_message:
            return jsonify({'response': "It looks like you forgot to type a message! 📎"})

        # دمج الشخصية مع رسالة المستخدم
        # نستخدم f-string لإخبار الموديل بوضوح عن دوره
        prompt = f"System Instruction: {CLIPPY_PERSONA}\n\nUser says: {user_message}"

        # توليد الرد من Gemini
        response = model.generate_content(prompt)

        return jsonify({'response': response.text})
    
    except Exception as e:
        return jsonify({'response': f"Oops! It looks like I ran into a technical glitch. Error: {str(e)} 📎"})

if __name__ == "__main__":
    app.run(debug=True)
