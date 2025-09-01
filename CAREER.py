from google import genai
import time
import threading
import os
import sys
import pygame
import requests
pygame.mixer.init()

if getattr(sys, 'frozen', False):
    app_path = os.path.dirname(sys.executable)
else:
    app_path = os.path.dirname(os.path.abspath(__file__))
os.chdir(app_path)

def resource_path(relative_path):
    """ Get absolute path to resource, works for dev and PyInstaller """
    try:
        # PyInstaller packs files into a temp folder _MEIPASS
        base_path = sys._MEIPASS
    except AttributeError:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

def play_music(path, volume, loop=-1):
    
    pygame.mixer.music.load(path)
    pygame.mixer.music.set_volume(volume)  # 0.0 to 1.0
    pygame.mixer.music.play(loop)  # -1 means loop forever

def questions():
    results = {}
    print()
    results["Q1"] = input(
        "1. Which school subject did you enjoy the most?\n"
        "A: Mathematics/Physics\n"
        "B: Biology/Chemistry\n"
        "C: Business/Economics\n"
        "D: Literature/History\n"
        "E: Arts/Design\n"
        "Enter your choice: "
    ).upper()
    print()
    results["Q2"] = input(
        "2. When solving a problem, you usually prefer:\n"
        "A: Logical calculations\n"
        "B: Practical, hands-on solutions\n"
        "C: Negotiation/strategy\n"
        "D: Expressing ideas creatively\n"
        "E: Helping people directly\n"
        "Enter your choice: "
    ).upper()
    print()
    results["Q3"] = input(
        "3. Which work style excites you more?\n"
        "A: Research, innovation, invention\n"
        "B: Patient care and healing\n"
        "C: Leadership & decision-making\n"
        "D: Storytelling, art, design\n"
        "E: Teaching, mentoring\n"
        "Enter your choice: "
    ).upper()
    print()
    results["Q4"] = input(
        "4. What motivates you most in a career?\n"
        "A: Discovering/creating new things\n"
        "B: Serving humanity\n"
        "C: Earning wealth & power\n"
        "D: Recognition/prestige\n"
        "E: Personal freedom & expression\n"
        "Enter your choice: "
    ).upper()
    print()
    results["Q5"] = input(
        "5. How do you like to work?\n"
        "A: With machines & tech\n"
        "B: With the human body\n"
        "C: With money & strategy\n"
        "D: With words & debates\n"
        "E: With visuals & creativity\n"
        "Enter your choice: "
    ).upper()
    print()
    results["Q6"] = input(
        "6. Which environment do you prefer?\n"
        "A: Lab/research\n"
        "B: Hospital/clinic\n"
        "C: Office/boardroom\n"
        "D: Court/parliament\n"
        "E: Studio/workshop\n"
        "F: Classroom/community\n"
        "Enter your choice: "
    ).upper()
    print()
    results["Q7"] = input(
        "7. How do you handle stress?\n"
        "A: By analyzing logically\n"
        "B: By staying calm & patient\n"
        "C: By taking bold risks\n"
        "D: By expressing myself creatively\n"
        "E: By debating/arguing solutions\n"
        "Enter your choice: "
    ).upper()
    print()
    results["Q8"] = input(
        "8. Which career dream feels closest to you?\n"
        "A: Inventing new technologies\n"
        "B: Becoming a doctor\n"
        "C: Running a company\n"
        "D: Becoming a lawyer/politician\n"
        "E: Becoming a designer/artist/performer\n"
        "F: Teaching & inspiring others\n"
        "Enter your choice: "
    ).upper()
    print()
    results["Q9"] = input(
        "9. What do you dislike the most in studies/work?\n"
        "A: Too much theory without application\n"
        "B: Monotonous routines\n"
        "C: High-pressure deadlines\n"
        "D: Too much math/science\n"
        "E: Too much people interaction\n"
        "Enter your choice: "
    ).upper()
    print()
    results["Q10"] = input(
        "10. Do you prefer stability or risk?\n"
        "A: Stability & security\n"
        "B: Balanced approach\n"
        "C: High risk, high reward\n"
        "Enter your choice: "
    ).upper()
    print()
    results["Q11"] = input(
        "11. Which role do you naturally take in a group?\n"
        "A: Problem solver\n"
        "B: Caregiver/supporter\n"
        "C: Leader/organizer\n"
        "D: Storyteller/creator\n"
        "E: Teacher/guide\n"
        "Enter your choice: "
    ).upper()
    print()
    results["Q12"] = input(
        "12. What kind of success appeals to you most?\n"
        "A: Innovations & patents\n"
        "B: Healing lives\n"
        "C: Money, influence, power\n"
        "D: Fame, recognition of creativity\n"
        "E: Impact on society/community\n"
        "Enter your choice: "
    ).upper()
    print()
    results["Q13"] = input(
        "13. How many years are you willing to study after 12th?\n"
        "A: 3 to 4 years (quick entry)\n"
        "B: 5 to 6 years (longer)\n"
        "C: 7+ years if needed\n"
        "Enter your choice: "
    ).upper()
    print()
    results["Q14"] = input(
        "14. Do you enjoy working with data, people, or ideas?\n"
        "A: Data\n"
        "B: People\n"
        "C: Ideas/Creativity\n"
        "Enter your choice: "
    ).upper()
    print()
    results["Q15"] = input(
        "15. Who inspires you most?\n"
        "A: Scientists/engineers\n"
        "B: Doctors/healers\n"
        "C: Entrepreneurs/CEOs\n"
        "D: Leaders/politicians/lawyers\n"
        "E: Artists/writers/designers\n"
        "F: Teachers/activists\n"
        "Enter your choice: "
    ).upper()
    print()
    return results

def generate_prompt(answers: dict) -> str:
    quiz = {
    "Q1": {
        "A": "Mathematics/Physics",
        "B": "Biology/Chemistry",
        "C": "Business/Economics",
        "D": "Literature/History",
        "E": "Arts/Design"
    },
    "Q2": {
        "A": "Logical calculations",
        "B": "Practical, hands-on solutions ",
        "C": "Negotiation/strategy",
        "D": "Expressing ideas creatively",
        "E": "Helping people directly"
    },
    "Q3": {
        "A": "Research, innovation, invention",
        "B": "Patient care and healing",
        "C": "Leadership & decision-making",
        "D": "Storytelling, art, design",
        "E": "Teaching, mentoring"
    },
    "Q4": {
        "A": "Discovering/creating new things",
        "B": "Serving humanity",
        "C": "Earning wealth & power",
        "D": "Recognition/prestige",
        "E": "Personal freedom & expression"
    },
    "Q5": {
        "A": "With machines & tech",
        "B": "With the human body",
        "C": "With money & strategy",
        "D": "With words & debates",
        "E": "With visuals & creativity"
    },
    "Q6": {
        "A": "Lab/research",
        "B": "Hospital/clinic",
        "C": "Office/boardroom",
        "D": "Court/parliament",
        "E": "Studio/workshop",
        "F": "Classroom/community"
    },
    "Q7": {
        "A": "By analyzing logically",
        "B": "By staying calm & patient",
        "C": "By taking bold risks",
        "D": "By expressing myself creatively",
        "E": "By debating/arguing solutions"
    },
    "Q8": {
        "A": "Inventing new technologies",
        "B": "Becoming a doctor",
        "C": "Running a company",
        "D": "Becoming a lawyer/politician",
        "E": "Becoming a designer/artist/performer",
        "F": "Teaching & inspiring others"
    },
    "Q9": {
        "A": "Too much theory without application",
        "B": "Monotonous routines",
        "C": "High-pressure deadlines",
        "D": "Too much math/science",
        "E": "Too much people interaction"
    },
    "Q10": {
        "A": "Stability & security",
        "B": "Balanced approach",
        "C": "High risk,high reward"
    },
    "Q11": {
        "A": "Problem solver",
        "B": "Caregiver/supporter",
        "C": "Leader/organizer",
        "D": "Storyteller/creator",
        "E": "Teacher/guide"
    },
    "Q12": {
        "A": "Innovations & patents",
        "B": "Healing lives",
        "C": "Money, influence, power",
        "D": "Fame, recognition of creativity",
        "E": "Impact on society/community"
    },
    "Q13": {
        "A": "3 to 4 years (quick entry)",
        "B": "5 to 6 years (longer)",
        "C": "7+ years if needed"
    },
    "Q14": {
        "A": "Data",
        "B": "People",
        "C": "Ideas/Creativity"
    },
    "Q15": {
        "A": "Scientists/engineers",
        "B": "Doctors/healers",
        "C": "Entrepreneurs/CEOs",
        "D": "Leaders/politicians/lawyers",
        "E": "Artists/writers/designers",
        "F": "Teachers/activists"
    }
}

    try:
        prompt = f"""
        Here are the quiz answers from a student:

        1. Which school subject did you enjoy the most? → {quiz["Q1"][answers.get("Q1")]}
        2. When solving a problem, you usually prefer: → {quiz["Q2"][answers.get("Q2")]}
        3. Which work style excites you more? → {quiz["Q3"][answers.get("Q3")]}
        4. What motivates you most in a career? → {quiz["Q4"][answers.get("Q4")]}
        5. How do you like to work? → {quiz["Q5"][answers.get("Q5")]}
        6. Which environment do you prefer? → {quiz["Q6"][answers.get("Q6")]}
        7. How do you handle stress? → {quiz["Q7"][answers.get("Q7")]}
        8. Which career dream feels closest to you? → {quiz["Q8"][answers.get("Q8")]}
        9. What do you dislike the most in studies/work? → {quiz["Q9"][answers.get("Q9")]}
        10. Do you prefer stability or risk? → {quiz["Q10"][answers.get("Q10")]}
        11. Which role do you naturally take in a group? → {quiz["Q11"][answers.get("Q11")]}
        12. What kind of success appeals to you most? → {quiz["Q12"][answers.get("Q12")]}
        13. How many years are you willing to study after 12th? → {quiz["Q13"][answers.get("Q13")]}
        14. Do you enjoy working with data, people, or ideas? → {quiz["Q14"][answers.get("Q14")]}
        15. Who inspires you most? → {quiz["Q15"][answers.get("Q15")]}

        Based on these answers, analyze the student's personality and recommend:
        1. The best-fit career path (one field).
        2. An alternative career option (one field).
        3. A short explanation (2-3 sentences).

        Return output strictly as JSON with this format:
        {{
          "best_fit": "...",
          "alternative": "...",
          "explanation": "..."
        }}
        """
    except Exception as e:
        prompt = "Error!"
    return prompt


def spinner(stop_event):
    spinner_chars = ['|', '/', '-', '\\']
    idx = 0
    print("Loading...",end=" ", flush=True)
    while not stop_event.is_set():
        print(spinner_chars[idx % len(spinner_chars)], end='\b', flush=True)
        idx += 1
        time.sleep(0.1)
    print(' ', end='\r', flush=True)  # Clear spinner character when done

def typeeffect(txt,delay=0.05):
    for ch in txt:
        print(ch, end='', flush=True)
        time.sleep(delay)


def generate_and_respond(parameters):
    
    try:
        # Prompt bana lo jaise tum abhi kar rahe ho
        prompt = generate_prompt(parameters)
        if prompt == "Error!":
            return "Error in generating prompt. Please try again."

        res = requests.post(
            "https://quiz-backend-ns6f.onrender.com/ask",
            json={"prompt": prompt}
        )

        data = res.json()
        if "best_fit" in data:
            return f"""Best Fit: {data['best_fit'].strip()}\nAlternative: {data['alternative'].strip()}\nReason: {data['explanation'].strip()}
            """
        elif "response" in data:
            return data["response"]
        else:
            return "Error: " + data.get("error", "Unknown error")

    except Exception as e:
        return f"An error occurred: {str(e)}"


music_thread = threading.Thread(target=play_music, args=(resource_path("SFX.wav"), 0.05))
music_thread.daemon = True  # Auto-kills with main program
music_thread.start()

while True:
    print()
    choice = input("Do you want to take the quiz (y/n): ").strip().lower()
    if choice != 'y':
        print("Exiting the quiz. Goodbye!")
        pygame.mixer.music.stop()
        break
    
    
    params = questions()
    stop_event = threading.Event()
    t = threading.Thread(target=spinner, args=(stop_event,))
    t.start()
    try:
        res = generate_and_respond(params)
    finally:
        stop_event.set()
        t.join()

    # typeeffect(res) # You can change the voice_id to select different voices
    
    
    typeeffect(res.strip())
    with open("response.txt", "w", encoding="utf-8") as f:
        f.write(res)
    print()
    input("Press Enter to continue...")
    

