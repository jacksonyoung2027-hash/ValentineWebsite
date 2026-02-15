from flask import Flask, render_template, request, session
import random

app = Flask(__name__)
app.secret_key = "supersecretkey123"  # Needed for sessions

reasons = [
    "You are the sexiest girl alive.",
    "Your laugh makes everything better.",
    "I love the way you think about things.",
    "Your smile lights up the room.",
    "You make even ordinary days exciting.",
    "I admire how kind you are to others.",
    "You have an amazing sense of humor.",
    "Your energy is contagious.",
    "You look incredible in everything you wear.",
    "I love how confident you are.",
    "You always know how to cheer me up.",
    "Your eyes are mesmerizing.",
    "I can’t stop thinking about you.",
    "You make my heart race.",
    "You are unbelievably smart.",
    "I love the way you express yourself.",
    "Your hugs are the best.",
    "You have the most adorable quirks.",
    "You make me laugh like no one else.",
    "Your text messages brighten my day.",
    "You are incredibly thoughtful.",
    "You have the perfect mix of fun and charm.",
    "You make stressful moments easier.",
    "I love how adventurous you are.",
    "You’re always full of surprises.",
    "You are charming in every way.",
    "Your smile is contagious.",
    "I love your energy when you dance.",
    "You are playful and fun to be around.",
    "I admire your creativity.",
    "Your jokes always make me laugh.",
    "You’re sweet and sassy at the same time.",
    "You have the best style.",
    "I love how passionate you are about things you care about.",
    "You are impossible to ignore.",
    "Your hugs feel like home.",
    "You make me feel like the luckiest person alive.",
    "You are witty and clever.",
    "You have an amazing sense of curiosity.",
    "Your laughter is my favorite sound.",
    "You brighten every room you walk into.",
    "You are irresistible.",
    "I love how playful you can be.",
    "You have a great sense of adventure.",
    "You are thoughtful in everything you do.",
    "Your personality is magnetic.",
    "You are confident and graceful.",
    "You make me feel special every day.",
    "I love how silly and funny you can be.",
    "You always know how to make me smile.",
    "You are unforgettable.",
    "You are the perfect mix of beauty and brains.",
    "I love how passionate you are.",
    "You are the reason I look forward to every day.",
    "I love your feet so freaking much",
    "You always taste like mint.",
    "You give the best kisses.",
    "You're so good at what you do.",
    "I LOVE YOU.",
    "uhh thinking of more, brb.",
    "I got some good ones coming..",
    "I LOVE YOU SO SO MUCH.",
    "I am the luckiest guy alive",
    "I can't wait to get married",
    "If you see this, type .GIVE ME STARBUCKS NOW 67 BOY. and I will send you 5 dollars on starbucks.",
    "You better actually be using this..."
]

@app.route("/", methods=["GET"])
def home():
    reason = None
    show_reason = False

    if request.args.get("click"):
        # Get last reason from session (or None)
        last_reason = session.get("last_reason")

        # Pick a new reason different from last
        new_reason = random.choice(reasons)
        while new_reason == last_reason and len(reasons) > 1:
            new_reason = random.choice(reasons)

        reason = new_reason
        session["last_reason"] = reason
        show_reason = True

    return render_template("index.html", reason=reason, show_reason=show_reason, name="Maya")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=3000, debug=True)