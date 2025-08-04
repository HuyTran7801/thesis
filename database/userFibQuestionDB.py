from database.dbCon import *


class UserFibQuestionDB:
    def __init__(self):
        self.__conn = DBConnection().get_connection()
        
    def create_user_question(self, user_id, question_id):
        cursor = self.__conn.cursor()
        cursor.execute("""
                       insert into thesis.user_fib_question (user_id, question_id)
                       select %s, %s
                       where not exists (
                           select 1 from thesis.user_fib_question uq where uq.question_id = %s
                       )
                       """, (user_id, question_id, question_id))
        self.__conn.commit()
        
    def delete_user_question(self, id):
        cursor = self.__conn.cursor()
        cursor.execute("""
                       delete from thesis.user_fib_question uq where uq.id = %s
                       """, (id,))
        self.__conn.commit()
        
    def delete_all(self):
        cursor = self.__conn.cursor()
        cursor.execute("""
                       delete from thesis.user_fib_question
                       """)
        self.__conn.commit()
        
    def get_user_question(self, user_id):
        cursor = self.__conn.cursor()
        cursor.execute("""
                       select q.id, q.question, q.answer, q.explanation, q.appear
                       from thesis.fib_question q, thesis.user_fib_question uq
                       where uq.user_id=%s and q.id = uq.question_id order by q.level_id, q.trial asc
                       """, (user_id,))
        return cursor.fetchall()
    
    # def get_user_question_by_question(self, user_id, question_id)
    
    def get_question_occurence(self, question_id):
        cursor = self.__conn.cursor()
        cursor.execute("""
                       select * from thesis.user_fib_question uq
                       where uq.question_id = %s
                       """, (question_id,))
        return cursor.fetchone()