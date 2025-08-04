from wordcloud import WordCloud 
import matplotlib.pyplot as plt 

my_name="rani kommata"
hashtags=["student","caring person","web developer","frontend developer","good person","Coder",
"student","caring person","web developer","frontend developer","good person","Coder",
"student","caring person","web developer","frontend developer","good person","Coder",
"student","caring person","web developer","frontend developer","good person","Coder",
"student","caring person","web developer","frontend developer","good person","Coder",
"student","caring person","web developer","frontend developer","good person","Coder",
"student","caring person","web developer","frontend developer","good person","Coder",
"student","caring person","web developer","frontend developer","good person","Coder",
"student","caring person","web developer","frontend developer","good person","Coder",
"student","caring person","web developer","frontend developer","good person","Coder",
"student","caring person","web developer","frontend developer","good person","Coder",
"student","caring person","web developer","frontend developer","good person","Coder",
"student","caring person","web developer","frontend developer","good person","Coder",
"student","caring person","web developer","frontend developer","good person","Coder",
"student","caring person","web developer","frontend developer","good person","Coder",
"student","caring person","web developer","frontend developer","good person","Coder",
"student","caring person","web developer",
"I am always eager to participate in class discussions",

"rani takes detailed notes during every lesson to review later.",

"The student enjoys science the most because of the hands-on experiments.",

"i am often helps her classmates with difficult assignments.",

"rani studies for at least two hours each evening.",

"The student recently won an award for academic excellence.",

"rani is also part of the school's debate team.",

"shannu asks thoughtful questions that show a deep understanding of the material.",

"The student hopes to attend a top university after graduating.""frontend developer","good person","Coder",
"student","caring person","web developer","frontend developer","good person","Coder",
"student","caring person","web developer","frontend developer","good person","Coder",
"student","caring person","web developer","frontend developer","good person","Coder",
"student","caring person","web developer","frontend developer","good person","Coder",
"student","caring person","web developer","frontend developer","good person","Coder",
"student","caring person","web developer","frontend developer","good person","Coder",
"student","caring person","web developer","frontend developer","good person","Coder",
"student","caring person","web developer","frontend developer","good person","Coder",
"student","caring person","web developer","frontend developer","good person","Coder",
"student","caring person","web developer","frontend developer","good person","Coder",
"student","caring person","web developer","frontend developer","good person","Coder",
"student","caring person","web developer","frontend developer","good person","Coder",
"student","caring person","web developer","frontend developer","good person","Coder",
"student","caring person","web developer","frontend developer","good person","Coder",
"student","caring person","web developer","frontend developer","good person","Coder",
"student","caring person","web developer","frontend developer","good person","Coder",
"student","caring person","web developer","frontend developer","good person","Coder",
"student","caring person","web developer","frontend developer","good person","Coder",
"student","caring person","web developer","frontend developer","good person","Coder",
"student","caring person","web developer","frontend developer","good person","Coder",
"student","caring person","web developer",
"I am always eager to participate in class discussions",

"rani takes detailed notes during every lesson to review later.",

"The student enjoys science the most because of the hands-on experiments.",

"i am often helps her classmates with difficult assignments.",

"rani studies for at least two hours each evening.",

"The student recently won an award for academic excellence.",

"rani is also part of the school's debate team.",

"shannu asks thoughtful questions that show a deep understanding of the material.",

"The student hopes to attend a top university after graduating."
"frontend developer","good person","Coder",
"student","caring person","web developer","frontend developer","good person","Coder",
"student","caring person","web developer","frontend developer","good person","Coder",
"student","caring person","web developer","frontend developer","good person","Coder",
"student","caring person","web developer","frontend developer","good person","Coder",
"student","caring person","web developer","frontend developer","good person","Coder",
"student","caring person","web developer","frontend developer","good person","Coder",
"student","caring person","web developer","frontend developer","good person","Coder",
"student","caring person","web developer","frontend developer","good person","Coder",
"student","caring person","web developer","frontend developer","good person","Coder",
"student","caring person","web developer","frontend developer","good person","Coder",
"student","caring person","web developer","frontend developer","good person","Coder",
"student","caring person","web developer","frontend developer","good person","Coder",
"student","caring person","web developer","frontend developer","good person","Coder",
"student","caring person","web developer","frontend developer","good person","Coder",
"student","caring person","web developer","frontend developer","good person","Coder",
"student","caring person","web developer","frontend developer","good person","Coder",
"student","caring person","web developer","frontend developer","good person","Coder",
"student","caring person","web developer","frontend developer","good person","Coder",
"student","caring person","web developer","frontend developer","good person","Coder",
"student","caring person","web developer","frontend developer","good person","Coder",
"student","caring person","web developer","frontend developer","good person","Coder",
"student","caring person","web developer","frontend developer","good person","Coder",
"student","caring person","web developer","frontend developer","good person","Coder",
"student","caring person","web developer","frontend developer","good person","Coder",
"student","caring person","web developer","frontend developer","good person","Coder",
"student","caring person","web developer","frontend developer","good person","Coder",
"student","caring person","web developer","frontend developer","good person","Coder",
"student","caring person","web developer","frontend developer","good person","Coder",
"student","caring person","web developer","frontend developer","good person","Coder",
"student","caring person","web developer","frontend developer","good person","Coder",
"student","caring person","web developer","frontend developer","good person","Coder",
"student","caring person","web developer","frontend developer","good person","Coder",
"student","caring person","web developer","frontend developer","good person","Coder",
"student","caring person","web developer","frontend developer","good person","Coder",
"student","caring person","web developer","frontend developer","good person","Coder"
"The student arrives at school every morning by 8:00 a.m.",

" I am always eager to participate in class discussions",

"rani takes detailed notes during every lesson to review later.",

"The student enjoys science the most because of the hands-on experiments.",

"i am often helps her classmates with difficult assignments.",

"rani studies for at least two hours each evening.",

"The student recently won an award for academic excellence.",

"rani is also part of the school's debate team.",

"shannu asks thoughtful questions that show a deep understanding of the material.",

"The student hopes to attend a top university after graduating."]



text=(my_name+' ')*1000+' '.join(hashtags*50)
wc=WordCloud(width=800,height=400,background_color="white").generate(text)
plt.figure(figsize=(10,5))
plt.imshow(wc,interpolation='bilinear')
plt.axis('off')
plt.show()