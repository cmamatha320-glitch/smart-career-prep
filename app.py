
from flask import Flask
app = Flask(__name__)

@app.route('/')
def home():
    return """
    <div style="text-align:center; font-family:Arial; background:#fdf2f8; padding:50px;">
    <div style="background:white; padding:40px; border-radius:20px; max-width:600px; margin:auto;">
    <h1 style="color:#be185d;">Smart Career Prep</h1>
    <h2>Welcome Ammu!</h2>
    <p>Nee dream job ki first step ikkada start avthundi.</p>
    <a href="/quiz"><button style="background:#ec4899; color:white; border:none; padding:15px 30px; border-radius:30px; font-size:18px; cursor:pointer;">Take Quiz 📝</button></a>
    <p>Made with love by Ammu</p>
    </div>
    </div>
    """

@app.route('/quiz')
def quiz():
    return """
    <div style="text-align:center; font-family:Arial; background:#fdf2f8; padding:30px;">
    <div style="background:white; padding:30px; border-radius:20px; max-width:600px; margin:auto; text-align:left;">
    <h1 style="color:#be185d; text-align:center;">Quick Quiz 📝</h1>
    <h3>1. HTML ante enti?</h3>
    <button onclick="check(this, true)">A) HyperText Markup Language</button><br><br>
    <button onclick="check(this, false)">B) HighText Machine Language</button><br><br>
    <h3>2. Python lo print chesela?</h3>
    <button onclick="check(this, false)">A) echo("Hi")</button><br><br>
    <button onclick="check(this, true)">B) print("Hi")</button><br><br>
    <h3>3. CSS enduku vadatharu?</h3>
    <button onclick="check(this, true)">A) Design kosam</button><br><br>
    <button onclick="check(this, false)">B) Database kosam</button><br><br>
    <a href="/"><button style="background:#ec4899; color:white; border:none; padding:12px 25px; border-radius:30px; cursor:pointer;">Back to Home</button></a>
    </div>
    </div>
    <script>
    function check(btn, correct){
      if(correct){ btn.style.background='green'; btn.style.color='white'; alert('Correct! 🎉'); }
      else{ btn.style.background='red'; btn.style.color='white'; alert('Try again! 💪'); }
    }
    </script>
    """

if __name__ == '__main__':
    app.run(debug=True)