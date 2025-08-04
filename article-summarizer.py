import tkinter as tk
import nltk
from textblob import TextBlob
from newspaper import Article

def summarize():

	url = utext.get('1.0',"end").strip()

	article = Article(url)
	article.download()
	article.parse()
	article.nlp()

	title.config(state='normal')
	author.config(state='normal')
	summary.config(state='normal')
	sentiment.config(state='normal')

	title.delete('1.0', 'end')
	title.insert('1.0', article.title)

	author.delete('1.0', 'end')
	author.insert('1.0', article.authors)
	
	summary.delete('1.0', 'end')
	summary.insert('1.0', article.summary)

	analysis = TextBlob(article.text)
	sentiment.delete('1.0', 'end')
	sentiment.insert('1.0', f'Polarity: {analysis.polarity}, Sentiment: {"positive" if analysis.polarity > 0 else "negative" if analysis.polarity < 0 else "neutral"}')

	title.config(state='disabled')
	author.config(state='disabled')
	summary.config(state='disabled')
	sentiment.config(state='disabled')

wind = tk.Tk()
wind.title('Article Summarizer')
wind.geometry('1200x600')         #Ideal is 750x600, When changing also change the below limits as well

tlabel = tk.Label(wind, text='Title')
tlabel.pack()

title = tk.Text(wind, height=1, width=140)
title.config(state='disabled', bg='#dddddd')
title.pack()

alabel = tk.Label(wind, text='Author(s)')
alabel.pack()

author = tk.Text(wind, height=1, width=140)
author.config(state='disabled', bg='#dddddd')
author.pack()

slabel = tk.Label(wind, text='Summary')
slabel.pack()

summary = tk.Text(wind, height=20, width=140)
summary.config(state='disabled', bg='#dddddd')
summary.pack()

selabel = tk.Label(wind, text='Sentiment Analysis')
selabel.pack()

sentiment = tk.Text(wind, height=1, width=140)
sentiment.config(state='disabled', bg='#dddddd')
sentiment.pack()

ulabel = tk.Label(wind, text='URL')
ulabel.pack()

utext = tk.Text(wind, height=1, width=140)
utext.pack()

btn = tk.Button(wind, text='Summarize', command=summarize)
btn.pack()

wind.mainloop()