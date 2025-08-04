from database.dbCon import *

class FibQuestionsDB:
    def __init__(self):
        self.__conn = DBConnection().get_connection()
    
    def create_question(self, question, answer, explanation, appear, trial, censor, level_id, domain_id):
        cursor = self.__conn.cursor()
        cursor.execute("""INSERT INTO thesis.fib_question (question,answer, explanation, appear, trial, censor, level_id, domain_id) 
                       VALUES (%s, %s, %s, %s, %s, %s, %s, %s)""", 
                       (question, answer, explanation, appear, trial, censor, level_id, domain_id))
        self.__conn.commit()
        
    def update_fail_attempt(self, question_id):
        cursor = self.__conn.cursor()
        cursor.execute("UPDATE thesis.fib_question SET trial = trial + 1 WHERE id = %s", (question_id,))
        self.__conn.commit()
        
    def update_appearance(self, question_id):
        cursor = self.__conn.cursor()
        cursor.execute("UPDATE thesis.fib_question SET appear = appear + 1 WHERE id = %s", (question_id,))
        self.__conn.commit()
        
    def update_censor(self, question_id):
        cursor = self.__conn.cursor()
        cursor.execute("UPDATE thesis.fib_question SET censor = 1 WHERE id = %s", (question_id,))
        self.__conn.commit()
        
    def update_level(self, question_id, level_id):
        cursor = self.__conn.cursor()
        cursor.execute("UPDATE thesis.fib_question SET level_id = %s WHERE id = %s", (level_id, question_id))
        self.__conn.commit()
        
    def get_all_questions(self):
        cursor = self.__conn.cursor()
        cursor.execute("""select * from thesis.fib_question""")
        return cursor.fetchall()
    
    def get_question(self, question_name):
        cursor = self.__conn.cursor()
        cursor.execute("""
                       select * from thesis.fib_question q
                       where q.question = %s
                       """, (question_name,))
        return cursor.fetchone()
    
    # def get_censored_question(self, question_name, censor):
    #     cursor = self.__conn.cursor()
    #     cursor.execute("""
    #                    select q.censor from thesis.question q
    #                    where q.question = %s and q.censor = %s
    #                    """, (question_name, censor))
    #     return cursor.fetchone()
    
    def get_all_questions_with_topic_and_number(self, domain_name, level_id, censor, num_of_questions):
        cursor = self.__conn.cursor()
        cursor.execute("""
                        select q.id, q.question, q.answer, q.explanation, q.appear
                        from thesis.fib_domain d, thesis.fib_question q
                        where d.domain = %s and q.level_id = %s and d.id = q.domain_id and q.censor=%s limit %s
                       """, (domain_name, level_id, censor, num_of_questions))
        return cursor.fetchall()
    
    def get_all_questions_with_topic(self, domain_name, level_id, censor):
        cursor = self.__conn.cursor()
        cursor.execute("""
                        select q.id, q.question, q.answer, q.explanation, q.appear
                        from thesis.fib_domain d, thesis.fib_question q
                        where d.domain = %s and q.level_id = %s and d.id = q.domain_id and q.censor=%s
                       """, (domain_name, level_id, censor))
        return cursor.fetchall()
    
    def get_all_questions_with_topic_censor(self, domain_name, censor):
        cursor = self.__conn.cursor()
        cursor.execute("""
                        select q.id, q.question, q.answer, q.explanation, q.appear
                        from thesis.fib_domain d, thesis.fib_question q
                        where d.domain = %s and d.id = q.domain_id and q.censor=%s
                       """, (domain_name, censor))
        return cursor.fetchall() 
    
    def delete_question(self, question_id):
        cursor = self.__conn.cursor()
        cursor.execute("""
                       delete from thesis.fib_question q where q.id = %s
                       """, (question_id,))
        self.__conn.commit()