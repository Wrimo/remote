import schedule
import time
import db
from sqlalchemy import select
from models import Question, QuestionResponse
from email_sender import send_email


def send_prompt_email(question: Question) -> QuestionResponse: 
    body = f"""
     {question.Category}

     {question.QuestionText}


     Write your answer anywhere and then reply to this email with the text!

    """

    print("sending email", question, body)

    try:
    # send_email("Lydia Cottrell", "LydiaJCottrell@gmail.com", "New Writing Prompt", body)
        send_email("Brennan Cottrell", "brennancurtiscottrell@gmail.com", f"Writing Prompt {question.QuestionID} - {question.Category}", body)
        response = QuestionResponse(QuestionID = question.QuestionID)
    except Exception as e:
        print("Could not send email:", type(e).__name__, "-", e)
    return response


def send_prompt_job():
    with db.SessionLocal() as session:
        stmt = (
            select(Question)
            .outerjoin(
                QuestionResponse,
                Question.QuestionID == QuestionResponse.QuestionID,
            )
            .where(QuestionResponse.QuestionID.is_(None))
            .order_by(Question.QuestionID)
            .limit(1)
        )

        next_question: Question =  session.execute(stmt).scalars().first()

        response: QuestionResponse = send_prompt_email(next_question)
        session.add(response)
        session.commit()




if __name__ == "__main__":
    db.init_db()
    send_prompt_job()

    schedule.every().saturday.at("09:00").do(send_prompt_job)

    while True:
        schedule.run_pending()
        time.sleep(5)

