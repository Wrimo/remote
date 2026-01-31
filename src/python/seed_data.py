from models import Question

def seed_questions(session) -> None:
    questions = [
        # =========================
        # Childhood
        # =========================
        Question(Category="Childhood", QuestionText="This is the first question in the section on Childhood. What's one memory you hold close and dear to your heart?"),
        Question(Category="Childhood", QuestionText="Do you have an earliest memory?"),
        Question(Category="Childhood", QuestionText="What do you remember about your siblings being born?"),
        Question(Category="Childhood", QuestionText="Growing up, did you feel more like your mom or your dad?"),
        Question(Category="Childhood", QuestionText="When did you first feel a special connection with your grandfather?"),
        Question(Category="Childhood", QuestionText="Describe a non-family member who had a large impact on your childhood."),
        Question(
            Category="Childhood",
            QuestionText="Describe your tennis experience. When did you start playing, what was your proudest moment, and why did you stop?",
        ),

        # =========================
        # Journey to Ukraine
        # =========================
        Question(Category="Journey to Ukraine", QuestionText="This is the first question in the section about Journeying to Ukraine. When did you decide you wanted to find your Ukrainian family?"),
        Question(Category="Journey to Ukraine", QuestionText="Why did you decide to become a missionary? Were you nervous?"),

        # =========================
        # Meeting the Family
        # =========================
        Question(Category="Meeting the Family", QuestionText="How did you find the right village?"),
        Question(Category="Meeting the Family", QuestionText="Who was the first family member you saw?"),
        Question(Category="Meeting the Family", QuestionText="What was the weather like?"),
        Question(Category="Meeting the Family", QuestionText="What did the buildings look like?"),
        Question(Category="Meeting the Family", QuestionText="How did they react to seeing you?"),
        Question(Category="Meeting the Family", QuestionText="What did you do with them?"),
        Question(Category="Meeting the Family", QuestionText="What did you say when you left?"),
        Question(Category="Meeting the Family", QuestionText="Have you seen the family again? When?"),
        Question(
            Category="Meeting the Family",
            QuestionText="Besides finding them in the first place, what was the most surprising thing about them?",
        ),

        # =========================
        # Parenting
        # =========================
        Question(Category="Parenting", QuestionText="What was the hardest part of becoming a parent?"),
        Question(Category="Parenting", QuestionText="What's something you think you did really well as a parent?"),
        Question(Category="Parenting", QuestionText="When did you decide to adopt?"),
        Question(Category="Parenting", QuestionText="What's the hardest part of becoming an empty-nester?"),

        # =========================
        # Advice
        # =========================
        Question(
            Category="Advice",
            QuestionText="What would you say to someone who is debating looking for their family? How do you start the process?",
        ),
        Question(Category="Advice", QuestionText="What's your biggest tip for an aspiring host?"),
        Question(Category="Advice", QuestionText="What's a skill everyone should learn?"),
    ]

    session.add_all(questions)
