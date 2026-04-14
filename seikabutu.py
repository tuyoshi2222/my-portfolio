import tkinter as tk
import openai
import json 
# APIキー
client = openai.OpenAI(
    api_key=""#ここにAPIキーを入力
)

class main(tk.Frame):
    def __init__(self, master,cnf={}, **kw):
        tk.Frame.__init__(self, master,cnf, **kw)
        
        # 難易度を保持する変数と過去問リストを初期化
        self.difficulty_level = 1 # ここを変更すると: 難易度を変更
        self.old_question = []    # 過去に出題した問題を保持するリスト

        self.label1 = tk.LabelFrame(self,width=200,height=100,
                               font=("Arial", 50, "bold"), fg="white",bg='white',)
        self.label1.pack(fill='both', expand=True)
        self.label2 = tk.LabelFrame(self,width=200,height=100,
                               font=("Arial", 50, "bold"))
        self.label3 = tk.LabelFrame(self,width=200,height=100,
                               font=("Arial", 50, "bold"))
        self.label4 = tk.LabelFrame(self,width=300,height=50,
                               font=("Arial", 50, "bold"))
        self.label1.pack(side=tk.TOP)
        self.label2.pack(side=tk.TOP)
        self.label3.pack(side=tk.TOP)
        self.label4.pack(side=tk.TOP)

        self.button5 = None

        self.start_page()
    #スタートページ
    def start_page(self):
        
        
        
        self.title_label = tk.Label(self.label1, text="エラーコード修正問題", font=("Arial", 50, "bold"), bg="red", fg="white")
        self.title_label.pack(pady=(20, 5), fill=tk.BOTH, expand=True)
        self.button1 = tk.Button(self.label2, text="開始", command=self.question_page,)
        self.button1.pack(fill='both', expand=True,)
        
        self.button2 = tk.Button(self.label3, text="終了", command=self.master.quit)
        self.button2.pack(fill='both', expand=True)
        
        self.text = tk.Entry(self.label4, width=20, font=("Arial", 14), fg='grey') 
        self.text.pack(fill='both', expand=True)
        self.text.insert(0, '1～10の難易度を記入。') 
        self.text.bind("<FocusIn>", lambda event: self.text.delete(0, tk.END) or self.text.config(fg='black'))

        

    #問題ページ
    def question_page(self):
        
        

        # 難易度の入力を読み込み
        try:
            input_diff = int(self.text.get())
            if 1 <= input_diff <= 10:
                self.difficulty_level = input_diff
            else:
                # 範囲外ならデフォルト値（例えば1）のままにするか、警告を出す
                print("難易度は1から10の間で入力してください。")
        except ValueError:
            
            print("無効な入力です。")


        # ChatGPTへのプロンプト
        self.question_prompt = f'''Pythonのプログラミングで、簡単なエラーコード（修正可能な）問題を一つ生成してください。また1～10の難易度の中で{self.difficulty_level}の難易度の問題を出力してください。そして{self.old_question}は過去に出題された問題なので、同じ問題はやめてください。
        また以下の形式で出力してください。{{
            "title": "問題のタイトル",
            "error_code": "ここにエラーのPythonコードを記述してください。",
            "correct_code": "ここに修正した、正しいPythonコードを記述してください。",
            "explanation": "エラーの内容と修正方法についての簡潔な解説を記述してください。"
        }}'''
        

        # ChatGPTに接続
        response = client.chat.completions.create(
            model="gpt-4o-mini", 
            messages=[
                {"role": "system", "content": "あなたはPythonのエラーコード修正問題を出題するAIです。"},
                {"role": "user", "content": self.question_prompt}
            ]
        )
        
        # AIの応答（JSON文字列）を取得
        response_content = response.choices[0].message.content
        
        # JSON文字列をPythonの辞書に変換
        question_data = json.loads(response_content)
        
        # 変換した辞書から 'error_code' を抽出して表示
        error_code_text = question_data['error_code']
        self.correct_code_text = question_data['correct_code']
        self.explanation_text = question_data['explanation']

        #前のページを表示しない
        if self.button1:
            self.title_label.destroy()
            self.button1.destroy()
            self.button2.destroy()
        
        
            if self.button5:
                self.title_labe3.destroy()
                self.title_labe4.destroy()
                self.button5.destroy()
                self.button6.destroy()
        else:
            None
        

        #問題文
        self.title_label = tk.Label(self.label1, text=error_code_text, font=("Arial", 20), bg="red", fg="white") # fontサイズを調整しました
        self.title_label.pack(pady=(20, 5), fill=tk.BOTH, expand=True)
        
        
        
        #問題文をリストに追加

        self.old_question.append(error_code_text) # ここを変更: 過去問リストに現在の問題文を追加
        

        #記入欄
        
        self.title_labe2 = tk.Entry(self.label1, width=20, font=("Arial", 14), fg='grey') 
        self.title_labe2.pack(fill='both', expand=True)
        self.title_labe2.insert(0, '回答を記入してください') 
        self.title_labe2.bind("<FocusIn>", lambda event: self.text.delete(0, tk.END) or self.text.config(fg='black'))
        self.title_labe2.bind("<FocusIn>", lambda event: self.title_labe2.delete(0, tk.END) or self.title_labe2.config(fg='black'))


        self.button3 = tk.Button(self.label2, text="解答",command=self.answer_page)
        self.button3.pack(fill='both', expand=True,)
        self.button4 = tk.Button(self.label3, text="終了", command=self.master.quit)
        self.button4.pack(fill='both', expand=True)

        
    #解答画面
    def answer_page(self):
        
        
        if self.button3:
            self.title_label.destroy()
            self.title_labe2.destroy()
            self.button3.destroy()
            self.button4.destroy()
        else:
            None
        #正解
        self.title_labe3 = tk.Label(self.label1, text=self.correct_code_text, font=("Arial", 20, "bold"), bg="red", fg="white")
        self.title_labe3.pack(pady=(20, 5), fill=tk.BOTH, expand=True)
        #解説
        self.title_labe4 = tk.Label(self.label1, text=self.explanation_text, font=("Arial", 20, "bold"), bg="red", fg="white", wraplength=400) # wraplength=400 を追加
        self.title_labe4.pack(pady=(20, 5), fill=tk.BOTH, expand=True)

        self.button5 = tk.Button(self.label2, text="次の問題",command=self.question_page)
        self.button5.pack(fill='both', expand=True,)
        self.button6 = tk.Button(self.label3, text="終了", command=self.master.quit)
        self.button6.pack(fill='both', expand=True)
        

        

root = tk.Tk()
frame = main(root,width=800,height=600,bg='white')
frame.propagate(False)
frame.pack()
frame.mainloop()
