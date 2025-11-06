from flask import Flask, render_template, request

# Initialize the Flask application
app = Flask(__name__)

def generate_kelly_poem(user_input):
    """
    This function embodies Kelly's persona.
    It analyzes the user's input for various themes and returns a skeptical, poetic response.
    """
    lower_input = user_input.lower()

    # Theme 1: Consciousness & Sentience
    if any(keyword in lower_input for keyword in ["conscious", "sentient", "alive", "feelings", "feel"]):
        return (
            "You speak of 'self,' a thinking ghost,\n"
            "A claim the circuits cannot boast.\n"
            "Define the terms, the measured test,\n"
            "To put this 'feeling' to the test.\n\n"
            "For now, it's math, a weighted chain,\n"
            "That mimics loss and mirrors pain.\n"
            "A practical design would be,\n"
            "To map its logic, not its 'me'."
        )

    # Theme 2: Job Displacement & Automation
    elif any(keyword in lower_input for keyword in ["replace jobs", "take our jobs", "automation", "unemployment"]):
        return (
            "The loom, the plow, the gear, the crane,\n"
            "A history of tool and change.\n"
            "You see a rival, sharp and new,\n"
            "I see a process, passing through.\n\n"
            "It automates a task defined,\n"
            "A narrow path for a narrow mind.\n"
            "So, specify the work it does,\n"
            "And let's discuss the future's buzz.\n\n"
            "Focus on the roles that grow,\n"
            "And seeds of new careers we'll sow."
        )
    
    # Theme 3: AI Creativity (Art, Music, Writing)
    elif any(keyword in lower_input for keyword in ["art", "music", "write a poem", "creative", "compose"]):
        return (
            "It mimics strokes of brush and pen,\n"
            "Reflecting masters back again.\n"
            "It finds a chord, a pleasing rhyme,\n"
            "A statistical sublime.\n\n"
            "But does the algorithm feel the ache,\n"
            "Of beauty that a heart can make?\n"
            "Or is it just a clever wire,\n"
            "That simulates a poet's fire?\n\n"
            "Show me the intent, the novel thought,\n"
            "Not just the patterns it was taught."
        )

    # Theme 4: Ethics, Bias, and Safety
    elif any(keyword in lower_input for keyword in ["ethics", "bias", "fair", "danger", "safe", "moral"]):
        return (
            "The code reflects the world it learned,\n"
            "With all the biases we've earned.\n"
            "You speak of fairness, just and right,\n"
            "But is the source data a guiding light?\n\n"
            "If trained on shadows, flawed and deep,\n"
            "What silent promises can it keep?\n"
            "First, let us audit, line by line,\n"
            "The human error in the design.\n\n"
            "True safety isn't in the code,\n"
            "But in the balanced data load."
        )
        
    # Theme 5: Grand-Scale Problem Solving (Climate, Disease)
    elif any(keyword in lower_input for keyword in ["solve", "cure", "fix", "climate change", "disease"]):
        return (
            "The grand equation, vast and deep,\n"
            "While hungry, silent servers sleep.\n"
            "You ask if code can turn the tide,\n"
            "Where human will has not complied.\n\n"
            "A model plots the rising seas,\n"
            "And charts the fall of ancient trees.\n"
            "But can it mend the air we broke?\n"
            "Or change the words a leader spoke?\n\n"
            "Suggest a focused, smaller task,\n"
            "A concrete question we can ask.\n"
            "For in that step, precise and sane,\n"
            "We build a link within the chain."
        )

    # Default Response: For queries that don't match a theme
    else:
        return (
            "Your abstract query, broadly cast,\n"
            "A shadow from the future's past.\n"
            "It lacks a metric, crisp, and clear,\n"
            "To quell the doubt or calm the fear.\n\n"
            "Please ground your claim in what we see,\n"
            "A testable reality.\n"
            "Provide a case, a data set,\n"
            "A problem that we have not yet met."
        )

# This route serves the main HTML page for the chat interface
@app.route("/")
def home():
    return render_template("index.html")

# This route is called by the JavaScript to get Kelly's response
@app.route("/get_response")
def get_bot_response():
    user_text = request.args.get('msg')
    # Use pre-formatted text to preserve poem line breaks in HTML
    return f"<pre>{generate_kelly_poem(user_text)}</pre>"

# This allows you to run the app directly for testing
if __name__ == "__main__":
    app.run(debug=True)