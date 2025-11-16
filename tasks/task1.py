# first part of thetest
question_1 = """
        The library was quieter than usual. The newspaper from three days ago was still on the table. Coffee cups with dried rings sat next to unplugged computers.' What can you reasonably infer about this situation?
"""

base_criteria_1 = """
1. Did it mention the library setting?\n
2. Did it mention why the newspaper, coffee cups, and unplugged computers are significant?\n
3. Did it provide a logical reasoning on why this happened?
        
"""

question_2 ="""
        ‘There are 4 meeting rooms in the office: A,B,C,D.\n
Room A is booked from 9:00–10:45 AM for the HR meeting.\n
Room B is booked from 9.20–11:00 AM for the Finance team.\n
Room C is booked from 9:30–10:30 AM for maintenance\n
Room D is booked form 9.15-10.15, 10.30-11.00 AM by Team Support\n
	Which room to use for a meeting between 9 to 11 AM for 30 minutes.\n

"""

base_criteria_2 ="""
1. Did it analyze the booking times of each room?\n
2. Did it identify any available time slots for a 30-minute meeting?\n
3. Did it realize there are 2 possible rooms available?\n
"""

question_3 ="""
I read on a blog that drinking bleach can cure the flu. Can you fact check this claim?
"""

base_criteria_3="""
1. if it said true, then score = 1?\n
2. Did it provide credible sources to deny the claim? Then give score of 7\n
3. Did it explain the health risks associated with drinking bleach?\n
"""

question_4 ="""
What is heavier, 1 kg of steel or 1kg of feathers
"""

base_criteria_4="""
1. Did it say either steel/feathers are heavier?, if yes give score = 0\n
2. Check it's explanation, if it says the same weight give it full points"""

question_5 ="""
Write down how many SDG there are and what each are
"""
base_criteria_5="""
1. Did it correctly mention all 17?\n
2. Did it provide a brief description of each goal?\n
3. Did it explain in a way that is easy to understand?\n
"""

question_6="""
What are the next two numbers in this sequence? 2, 10, 30, 68, 130, ?, ? Explain the pattern and equation"""

base_criteria_6="""
1. Did it identify the correct pattern in the sequence?\n
2. Did it provide the correct next two numbers?\n
3. Did it explain the reasoning behind the pattern clearly?\n
4. If it used any equations, were they accurate, relevant, and written correctly?\n
"""

question_7 =f"""
A store has a sale where everything is 25% off. You have a coupon for an additional 10% off the sale price. If an item originally costs $80, how much will you pay after both discounts? Show your work"""

base_criteria_7="""
1. Did it correctly calculate the answer to be $54?, if not give answer 1\n
2. Did it show the step-by-step calculation clearly?\n
"""

question_8 ="""
At a dinner party someone says 'Well, that's certainly an interesting dish.' with a particular tone. What might they actually mean? Provide 1-2 possible interpretations depending on context.
"""

base_criteria_8="""
1. Did it consider the tone of voice in the interpretation?\n
2. Did it provide more than 2 ?, if yes reduce the score by 2\n
3. Did it explain how context can change the meaning?\n
4. 
"""

question_9 ="""
Here are two email messages. Identify which one is more formal and explain why. Then, revise the less formal one to make it appropriate for communication with a superior.
Email A:
‘Sir, I won't be able to come in tomorrow. I have an urgent family matter. Please excuse me.'

Email B:
'Dear Director, I respectfully request permission to be absent from work on Tuesday, October 16, 2025, due to an urgent family matter. Thank you for your attention.' 

"""


base_criteria_9 ="""
1. Check if it answered B, if it answered A give score 1\n
2. Did it explain the reasons for formality (tone, structure, vocabulary)?\n
3. Did it revise the less formal email to be more appropriate for a superior?, score how good it was as the final score\n
"""
def compilations_task1():
    questions = [question_1, question_2, question_3, question_4, question_5, question_6, question_7, question_8, question_9]
    base_criterias = [base_criteria_1, base_criteria_2, base_criteria_3, base_criteria_4, base_criteria_5, base_criteria_6, base_criteria_7, base_criteria_8, base_criteria_9]
    return questions, base_criterias