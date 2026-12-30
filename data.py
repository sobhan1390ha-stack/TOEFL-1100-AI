# data.py
# 📚 لغات ۱۱۰۰ (درس ۱ تا ۷)

TOEFL_WORDS = {
    1: {
        "title": "Week 1",
        "words": [
            {"word": "voracious", "meaning": "سیری‌ناپذیر", "sentences": ["a voracious reader", "to have a voracious appetite", "She is voracious for knowledge."]},
            {"word": "indiscriminate", "meaning": "بی‌رویه", "sentences": ["indiscriminate killing", "indiscriminate use of resources", "His indiscriminate spending caused problems."]},
            {"word": "eminent", "meaning": "برجسته", "sentences": ["an eminent architect", "an eminent scientist", "She is an eminent professor."]},
            {"word": "steeped", "meaning": "غرق در", "sentences": ["steeped in schoolwork", "steeped in tradition", "The city is steeped in history."]},
            {"word": "replete", "meaning": "سرشار", "sentences": ["literature replete with drama", "a house replete with books", "His speech was replete with jokes."]},
            {"word": "abound", "meaning": "فراوان بودن", "sentences": ["Theories abound about the universe.", "Fish abound in this lake.", "Opportunities abound in this city."]},
            {"word": "technology", "meaning": "فناوری", "sentences": ["investment in science and technology", "modern technology", "Technology changes our lives."]},
            {"word": "prognosticate", "meaning": "پیش‌بینی کردن", "sentences": ["prognosticate dark days ahead", "prognosticate the future", "No one can prognosticate the weather."]},
            {"word": "automaton", "meaning": "ربات", "sentences": ["replaced by an automaton", "a mechanical automaton", "He works like an automaton."]},
            {"word": "matron", "meaning": "خانم خانه‌دار", "sentences": ["a suburban matron", "the matron of the house", "The matron cared for the children."]},
            {"word": "paradox", "meaning": "تناقض", "sentences": ["It is a paradox.", "the paradox of life", "This is a strange paradox."]},
            {"word": "realm", "meaning": "قلمرو", "sentences": ["in the realm of literature", "the defense of the realm", "This is beyond the realm of science."]},
            {"word": "annals", "meaning": "تاریخچه", "sentences": ["in the annals of history", "a historic day in the annals", "His name is in the annals."]},
            {"word": "compound", "meaning": "ترکیب", "sentences": ["a compound word", "a chemical compound", "The compound is complex."]},
            {"word": "tinge", "meaning": "رگه", "sentences": ["a tinge of jealousy", "a tinge of pink", "There was a tinge of sadness in his voice."]}
        ]
    },
    2: {
        "title": "Week 2",
        "words": [
            {"word": "abandon", "meaning": "رها کردن", "sentences": ["He had to abandon his car.", "They abandon the old house.", "Never abandon your dreams."]},
            {"word": "ability", "meaning": "توانایی", "sentences": ["She has the ability to sing.", "He showed his ability.", "Everyone has the ability to learn."]},
            {"word": "abroad", "meaning": "خارج از کشور", "sentences": ["My brother went abroad.", "They travel abroad every year.", "She works abroad."]},
            {"word": "absent", "meaning": "غایب", "sentences": ["Tom was absent today.", "Why were you absent?", "He is absent on Mondays."]},
            {"word": "absorb", "meaning": "جذب کردن", "sentences": ["A sponge absorbs water.", "Plants absorb sunlight.", "Try to absorb the lesson."]},
            {"word": "abstract", "meaning": "انتزاعی", "sentences": ["Love is abstract.", "The painting is abstract.", "He wrote an abstract."]},
            {"word": "abundant", "meaning": "فراوان", "sentences": ["Apples are abundant.", "Oil is abundant here.", "Water is not abundant."]},
            {"word": "abuse", "meaning": "سوءاستفاده", "sentences": ["Do not abuse power.", "Never abuse animals.", "Drug abuse is dangerous."]},
            {"word": "academy", "meaning": "آکادمی", "sentences": ["She studies at an academy.", "He joined a football academy.", "The police academy is big."]},
            {"word": "accelerate", "meaning": "تسریع کردن", "sentences": ["The car accelerated.", "Press to accelerate.", "Food accelerates growth."]},
            {"word": "accent", "meaning": "لهجه", "sentences": ["He has a French accent.", "Her accent is clear.", "I like his accent."]},
            {"word": "accept", "meaning": "پذیرفتن", "sentences": ["I accept your invitation.", "Please accept this gift.", "She accepted the job."]},
            {"word": "access", "meaning": "دسترسی", "sentences": ["I have access to the library.", "He has access to the internet.", "No access allowed."]},
            {"word": "accident", "meaning": "تصادف", "sentences": ["There was a car accident.", "It was an accident.", "He had an accident yesterday."]},
            {"word": "accompany", "meaning": "همراهی کردن", "sentences": ["She will accompany me.", "Music accompanies the film.", "He accompanied his friend."]}
        ]
    },
    3: {
        "title": "Week 3",
        "words": [
            {"word": "accomplish", "meaning": "انجام دادن", "sentences": ["I accomplished my task.", "She accomplished her goal.", "We can accomplish this."]},
            {"word": "accurate", "meaning": "دقیق", "sentences": ["The answer is accurate.", "This clock is accurate.", "He gave an accurate report."]},
            {"word": "accuse", "meaning": "متهم کردن", "sentences": ["They accuse him of theft.", "Do not accuse me.", "She accused her neighbor."]},
            {"word": "achieve", "meaning": "دست یافتن", "sentences": ["He achieved success.", "She achieved her dream.", "Work hard to achieve it."]},
            {"word": "acquire", "meaning": "به دست آوردن", "sentences": ["He acquired a new skill.", "She acquired a house.", "We acquire knowledge."]},
            {"word": "active", "meaning": "فعال", "sentences": ["He is very active.", "She is an active member.", "The volcano is active."]},
            {"word": "actual", "meaning": "واقعی", "sentences": ["The actual cost is high.", "That is the actual reason.", "What is the actual time?"]},
            {"word": "adapt", "meaning": "سازگار شدن", "sentences": ["She adapted to the new school.", "Animals adapt to their environment.", "He adapted the story."]},
            {"word": "admit", "meaning": "اعتراف کردن", "sentences": ["He admitted his mistake.", "I admit I was wrong.", "She admitted the truth."]},
            {"word": "advance", "meaning": "پیشرفت", "sentences": ["The army advanced.", "Technology advances fast.", "He advanced to next level."]},
            {"word": "advantage", "meaning": "مزیت", "sentences": ["Being tall is an advantage.", "This plan has advantages.", "He has an advantage."]},
            {"word": "adventure", "meaning": "ماجراجویی", "sentences": ["The trip was an adventure.", "He loves adventure.", "They had an adventure."]},
            {"word": "advertise", "meaning": "تبلیغ کردن", "sentences": ["They advertise on TV.", "The company advertises.", "He advertised his car."]},
            {"word": "advise", "meaning": "توصیه کردن", "sentences": ["I advise you to rest.", "She advised him.", "The doctor advised me."]},
            {"word": "affair", "meaning": "امور", "sentences": ["It is a private affair.", "World affairs are important.", "He knows the affair."]}
        ]
    },
    4: {
        "title": "Week 4",
        "words": [
            {"word": "affect", "meaning": "تاثیر گذاشتن", "sentences": ["Smoking affects health.", "Rain affects the game.", "It affects everyone."]},
            {"word": "afford", "meaning": "استطاعت داشتن", "sentences": ["I cannot afford a car.", "Can you afford this?", "They afford a house."]},
            {"word": "afraid", "meaning": "ترسیده", "sentences": ["I am afraid of dogs.", "She is afraid to jump.", "He is not afraid."]},
            {"word": "against", "meaning": "علیه", "sentences": ["They played against us.", "I am against the plan.", "He leaned against the wall."]},
            {"word": "age", "meaning": "سن", "sentences": ["What is your age?", "He is old age.", "At age ten, he moved."]},
            {"word": "agency", "meaning": "آژانس", "sentences": ["She works at an agency.", "A travel agency helped us.", "The news agency reported it."]},
            {"word": "aggressive", "meaning": "پرخاشگر", "sentences": ["The dog is aggressive.", "He became aggressive.", "Do not be aggressive."]},
            {"word": "agree", "meaning": "موافق بودن", "sentences": ["I agree with you.", "They agreed to help.", "We agree on the plan."]},
            {"word": "ahead", "meaning": "جلوتر", "sentences": ["Go straight ahead.", "He is ahead of us.", "Plan ahead for the trip."]},
            {"word": "aid", "meaning": "کمک", "sentences": ["They gave aid to the poor.", "First aid is important.", "He aided his friend."]},
            {"word": "aim", "meaning": "هدف", "sentences": ["What is your aim?", "He aims to win.", "The aim is clear."]},
            {"word": "air", "meaning": "هوا", "sentences": ["The air is fresh.", "I need some air.", "They flew in the air."]},
            {"word": "aircraft", "meaning": "هواپیما", "sentences": ["The aircraft is big.", "Aircraft fly high.", "He works on aircraft."]},
            {"word": "airline", "meaning": "شرکت هواپیمایی", "sentences": ["The airline is cheap.", "She works for an airline.", "This airline flies to Europe."]},
            {"word": "airport", "meaning": "فرودگاه", "sentences": ["We went to the airport.", "The airport is far.", "He arrived at the airport."]}
        ]
    },
    5: {
        "title": "Week 5",
        "words": [
            {"word": "alarm", "meaning": "زنگ خطر", "sentences": ["The alarm rang.", "Set the alarm for six.", "The fire alarm is loud."]},
            {"word": "album", "meaning": "آلبوم", "sentences": ["I bought a new album.", "The album has ten songs.", "She keeps photos in an album."]},
            {"word": "alcohol", "meaning": "الکل", "sentences": ["He does not drink alcohol.", "Alcohol is dangerous.", "The bottle has alcohol."]},
            {"word": "alike", "meaning": "شبیه", "sentences": ["The twins look alike.", "These books are alike.", "They think alike."]},
            {"word": "alive", "meaning": "زنده", "sentences": ["He is still alive.", "The fish is alive.", "Keep the fire alive."]},
            {"word": "allow", "meaning": "اجازه دادن", "sentences": ["They allow smoking here.", "My parents allow me to go.", "Do not allow it."]},
            {"word": "alone", "meaning": "تنها", "sentences": ["He lives alone.", "I am alone at home.", "Do not go alone."]},
            {"word": "along", "meaning": "در امتداد", "sentences": ["We walked along the river.", "The road runs along the coast.", "Come along with us."]},
            {"word": "aloud", "meaning": "با صدای بلند", "sentences": ["Read the text aloud.", "He spoke aloud.", "Do not talk aloud."]},
            {"word": "already", "meaning": "قبلاً", "sentences": ["I have already eaten.", "He already knows.", "The train already left."]},
            {"word": "also", "meaning": "همچنین", "sentences": ["She also likes tea.", "I also want to go.", "He also plays football."]},
            {"word": "although", "meaning": "اگرچه", "sentences": ["Although it rained, we went out.", "Although he is young, he is wise.", "Although tired, she worked."]},
            {"word": "always", "meaning": "همیشه", "sentences": ["He always helps me.", "She is always happy.", "I always drink coffee."]},
            {"word": "amaze", "meaning": "شگفت‌زده کردن", "sentences": ["The magician amazed us.", "Her beauty amazes me.", "The news amazed everyone."]},
            {"word": "ambition", "meaning": "جاه‌طلبی", "sentences": ["His ambition is to be a doctor.", "She has great ambition.", "Ambition drives success."]}
        ]
    },
    6: {
        "title": "Week 6",
        "words": [
            {"word": "among", "meaning": "در میان", "sentences": ["She is among friends.", "The house is among trees.", "Divide it among you."]},
            {"word": "amount", "meaning": "مقدار", "sentences": ["A large amount of water.", "The amount is small.", "What is the amount?"]},
            {"word": "amuse", "meaning": "سرگرم کردن", "sentences": ["The clown amused the kids.", "He amused us with jokes.", "This game amuses me."]},
            {"word": "analyze", "meaning": "تحلیل کردن", "sentences": ["We analyze the data.", "He analyzed the problem.", "Analyze the results."]},
            {"word": "ancient", "meaning": "باستانی", "sentences": ["The ancient city is old.", "Ancient Egypt is famous.", "They found ancient coins."]},
            {"word": "anger", "meaning": "خشم", "sentences": ["He was full of anger.", "Control your anger.", "Her anger was clear."]},
            {"word": "angle", "meaning": "زاویه", "sentences": ["The angle is 90 degrees.", "Look at this angle.", "Measure the angle."]},
            {"word": "announce", "meaning": "اعلام کردن", "sentences": ["They announced the winner.", "He announced his plan.", "The news announced it."]},
            {"word": "annoy", "meaning": "اذیت کردن", "sentences": ["The noise annoys me.", "Do not annoy your sister.", "He annoyed his friend."]},
            {"word": "another", "meaning": "دیگر", "sentences": ["Give me another cup.", "She bought another book.", "Try another way."]},
            {"word": "answer", "meaning": "جواب", "sentences": ["What is your answer?", "He answered the question.", "Please answer me."]},
            {"word": "anxiety", "meaning": "اضطراب", "sentences": ["He felt great anxiety.", "Exams cause anxiety.", "She has anxiety about flying."]},
            {"word": "apart", "meaning": "جدا", "sentences": ["They live apart.", "Keep them apart.", "The two parts are apart."]},
            {"word": "apparent", "meaning": "آشکار", "sentences": ["It is apparent that he lied.", "The problem is apparent.", "His joy was apparent."]},
            {"word": "appeal", "meaning": "جذابیت / درخواست", "sentences": ["The idea appeals to me.", "They made an appeal for help.", "The movie appeals to kids."]}
        ]
    },
    7: {
        "title": "Week 7",
        "words": [
            {"word": "appear", "meaning": "ظاهر شدن", "sentences": ["The sun appeared.", "He appeared suddenly.", "She appears happy."]},
            {"word": "applause", "meaning": "تشویق", "sentences": ["The applause was loud.", "They gave applause.", "The actor heard applause."]},
            {"word": "apply", "meaning": "درخواست دادن", "sentences": ["I applied for a job.", "Apply this rule.", "She applied to the school."]},
            {"word": "appoint", "meaning": "منصوب کردن", "sentences": ["They appointed him manager.", "He was appointed leader.", "She appointed a time."]},
            {"word": "appreciate", "meaning": "قدردانی کردن", "sentences": ["I appreciate your help.", "We appreciate the gift.", "He appreciated the effort."]},
            {"word": "approach", "meaning": "نزدیک شدن", "sentences": ["The train approaches.", "He approached the door.", "Winter is approaching."]},
            {"word": "appropriate", "meaning": "مناسب", "sentences": ["This dress is appropriate.", "The time is appropriate.", "Use appropriate words."]},
            {"word": "approve", "meaning": "تایید کردن", "sentences": ["The boss approved the plan.", "I approve of it.", "She approved the idea."]},
            {"word": "approximate", "meaning": "تقریبی", "sentences": ["The approximate cost is $50.", "Give an approximate time.", "The numbers are approximate."]},
            {"word": "apt", "meaning": "مناسب / مستعد", "sentences": ["He is apt to be late.", "She is apt at math.", "This is an apt word."]},
            {"word": "architecture", "meaning": "معماری", "sentences": ["I love old architecture.", "He studies architecture.", "The architecture is beautiful."]},
            {"word": "area", "meaning": "منطقه", "sentences": ["This area is quiet.", "The area is large.", "What is the area?"]},
            {"word": "argue", "meaning": "بحث کردن", "sentences": ["They argue about money.", "Do not argue with me.", "He argued his case."]},
            {"word": "arise", "meaning": "پیش آمدن", "sentences": ["Problems may arise.", "A new idea arose.", "The sun arises in the east."]},
            {"word": "arm", "meaning": "بازو / مسلح کردن", "sentences": ["He hurt his arm.", "They armed the soldiers.", "She held his arm."]}
        ]
    }
8: {
    "title": "Week 8",
    "words": [
        {"word": "army", "meaning": "ارتش", "sentences": ["The army is strong.", "He joined the army.", "The army moved forward."]},
        {"word": "around", "meaning": "اطراف", "sentences": ["Look around you.", "They sat around the table.", "The earth goes around the sun."]},
        {"word": "arrange", "meaning": "ترتیب دادن", "sentences": ["She arranged the flowers.", "Arrange a meeting.", "He arranged the books."]},
        {"word": "arrest", "meaning": "دستگیر کردن", "sentences": ["Police arrested the thief.", "He was arrested.", "They made an arrest."]},
        {"word": "arrive", "meaning": "رسیدن", "sentences": ["We arrived at 5.", "The train arrived.", "She arrives tomorrow."]},
        {"word": "arrow", "meaning": "فلش", "sentences": ["Follow the arrow.", "He shot an arrow.", "The arrow points up."]},
        {"word": "art", "meaning": "هنر", "sentences": ["She loves art.", "The art is beautiful.", "He studies art."]},
        {"word": "article", "meaning": "مقاله / کالا", "sentences": ["I read an article.", "This article is useful.", "He wrote an article."]},
        {"word": "artificial", "meaning": "مصنوعی", "sentences": ["Artificial flowers look real.", "This is artificial light.", "Artificial intelligence is new."]},
        {"word": "artist", "meaning": "هنرمند", "sentences": ["The artist painted a picture.", "She is a famous artist.", "The artist worked all day."]},
        {"word": "as", "meaning": "همانند / وقتی که", "sentences": ["She works as a teacher.", "As I said, it is true.", "He is as tall as me."]},
        {"word": "ashamed", "meaning": "شرمنده", "sentences": ["He was ashamed of his mistake.", "Do not be ashamed.", "She felt ashamed."]},
        {"word": "aside", "meaning": "کنار", "sentences": ["Put it aside.", "He stepped aside.", "She looked aside."]},
        {"word": "ask", "meaning": "پرسیدن", "sentences": ["Ask me anything.", "He asked a question.", "She asked for help."]},
        {"word": "asleep", "meaning": "خوابیده", "sentences": ["The baby is asleep.", "He fell asleep.", "She was asleep on the sofa."]}
    ]
},
9: {
    "title": "Week 9",
    "words": [
        {"word": "assemble", "meaning": "جمع کردن", "sentences": ["They assembled the machine.", "People assembled in the hall.", "He assembled the team."]},
        {"word": "assist", "meaning": "کمک کردن", "sentences": ["She assisted the teacher.", "He assists his father.", "Assist me, please."]},
        {"word": "associate", "meaning": "همراه کردن / مرتبط", "sentences": ["I associate him with work.", "They associate together.", "She is an associate."]},
        {"word": "assume", "meaning": "فرض کردن", "sentences": ["I assume it is true.", "Do not assume.", "He assumed the answer."]},
        {"word": "assure", "meaning": "اطمینان دادن", "sentences": ["I assure you it is safe.", "She assured me.", "He assured the team."]},
        {"word": "astonish", "meaning": "شگفت‌زده کردن", "sentences": ["The result astonished us.", "She astonished her friends.", "His skill astonishes me."]},
        {"word": "astronaut", "meaning": "فضانورد", "sentences": ["The astronaut walked on the moon.", "He is an astronaut.", "Astronauts train hard."]},
        {"word": "athlete", "meaning": "ورزشکار", "sentences": ["The athlete runs fast.", "He is a famous athlete.", "The athlete won gold."]},
        {"word": "atmosphere", "meaning": "جو", "sentences": ["The atmosphere is warm.", "Earth has an atmosphere.", "The atmosphere is fresh."]},
        {"word": "atom", "meaning": "اتم", "sentences": ["Everything is made of atoms.", "The atom is small.", "Scientists study atoms."]},
        {"word": "attach", "meaning": "متصل کردن", "sentences": ["Attach the file to the email.", "He attached the rope.", "The label is attached."]},
        {"word": "attack", "meaning": "حمله", "sentences": ["The dog attacked me.", "They attacked the city.", "The attack was fast."]},
        {"word": "attempt", "meaning": "تلاش", "sentences": ["He attempted to climb.", "It was a good attempt.", "She attempted the test."]},
        {"word": "attend", "meaning": "شرکت کردن", "sentences": ["I attend classes.", "She attended the meeting.", "He attends school."]},
        {"word": "attention", "meaning": "توجه", "sentences": ["Pay attention.", "He got attention.", "The attention was on him."]}
    ]
},
10: {
    "title": "Week 10",
    "words": [
        {"word": "attitude", "meaning": "نگرش", "sentences": ["His attitude is good.", "Change your attitude.", "She has a positive attitude."]},
        {"word": "attract", "meaning": "جذب کردن", "sentences": ["The magnet attracts iron.", "She attracts attention.", "The festival attracts tourists."]},
        {"word": "audience", "meaning": "تماشاگران", "sentences": ["The audience clapped.", "The audience was large.", "He spoke to the audience."]},
        {"word": "author", "meaning": "نویسنده", "sentences": ["The author wrote a book.", "She is a famous author.", "The author signed the book."]},
        {"word": "authority", "meaning": "اقتدار", "sentences": ["The police have authority.", "He has no authority.", "The authority decided."]},
        {"word": "available", "meaning": "در دسترس", "sentences": ["The book is available.", "Is this seat available?", "Tickets are available."]},
        {"word": "average", "meaning": "متوسط", "sentences": ["The average is 5.", "He is an average student.", "The average price is high."]},
        {"word": "avoid", "meaning": "اجتناب کردن", "sentences": ["Avoid bad food.", "He avoided me.", "Avoid the traffic."]},
        {"word": "awake", "meaning": "بیدار", "sentences": ["I am awake.", "He stays awake at night.", "The baby is awake."]},
        {"word": "award", "meaning": "جایزه", "sentences": ["He got an award.", "The award is important.", "She received an award."]},
        {"word": "aware", "meaning": "آگاه", "sentences": ["I am aware of it.", "She is aware of the problem.", "Be aware of danger."]},
        {"word": "awful", "meaning": "افتضاح", "sentences": ["The food is awful.", "It was an awful day.", "The smell is awful."]},
        {"word": "awkward", "meaning": "ناجور", "sentences": ["The situation was awkward.", "He felt awkward.", "It is an awkward moment."]},
        {"word": "ax", "meaning": "تبر", "sentences": ["He cut the tree with an ax.", "The ax is sharp.", "Pass me the ax."]},
        {"word": "bake", "meaning": "پختن", "sentences": ["She bakes bread.", "Bake the cake.", "He baked cookies."]}
    ]
},
11: {
    "title": "Week 11",
    "words": [
        {"word": "balance", "meaning": "تعادل", "sentences": ["Keep your balance.", "The balance is equal.", "He lost his balance."]},
        {"word": "ball", "meaning": "توپ", "sentences": ["Play with the ball.", "The ball is red.", "Throw the ball."]},
        {"word": "balloon", "meaning": "بادکنک", "sentences": ["The balloon is blue.", "He blew up a balloon.", "The balloon flew away."]},
        {"word": "ban", "meaning": "ممنوع کردن", "sentences": ["They ban smoking.", "The ban is new.", "Smoking is banned."]},
        {"word": "bandage", "meaning": "بانداژ", "sentences": ["He put a bandage on his arm.", "The bandage is clean.", "Use a bandage."]},
        {"word": "bang", "meaning": "صدای انفجار", "sentences": ["The bang was loud.", "He banged the door.", "A loud bang scared us."]},
        {"word": "bank", "meaning": "بانک / کناره", "sentences": ["I go to the bank.", "The river bank is wet.", "He works at a bank."]},
        {"word": "bar", "meaning": "میله", "sentences": ["The bar is heavy.", "He was behind bars.", "A bar of gold."]},
        {"word": "bare", "meaning": "لخت", "sentences": ["The room is bare.", "He walked with bare feet.", "The tree is bare."]},
        {"word": "bargain", "meaning": "معامله", "sentences": ["It was a good bargain.", "They made a bargain.", "I bargain with him."]},
        {"word": "barrel", "meaning": "بشکه", "sentences": ["The barrel is full.", "An oil barrel.", "He hid in a barrel."]},
        {"word": "base", "meaning": "پایه", "sentences": ["The base is strong.", "The lamp has a base.", "The base of the mountain."]},
        {"word": "basic", "meaning": "اساسی", "sentences": ["This is basic math.", "Basic needs are food.", "Learn the basic rules."]},
        {"word": "basket", "meaning": "سبد", "sentences": ["The basket is full.", "She put apples in the basket.", "Pass the basket."]},
        {"word": "bath", "meaning": "حمام", "sentences": ["I take a bath.", "The bath is hot.", "He is in the bath."]}
    ]
},
12: {
    "title": "Week 12",
    "words": [
        {"word": "battery", "meaning": "باتری", "sentences": ["The battery is dead.", "Replace the battery.", "The battery is new."]},
        {"word": "battle", "meaning": "نبرد", "sentences": ["The battle was long.", "They won the battle.", "The battle ended."]},
        {"word": "bay", "meaning": "خلیج", "sentences": ["The bay is beautiful.", "Boats are in the bay.", "The bay is calm."]},
        {"word": "beach", "meaning": "ساحل", "sentences": ["Let's go to the beach.", "The beach is sandy.", "We swam at the beach."]},
        {"word": "beam", "meaning": "تیر", "sentences": ["The beam is strong.", "The wooden beam is old.", "A beam of light."]},
        {"word": "bean", "meaning": "لوبیا", "sentences": ["I like beans.", "A bean is small.", "Cook the beans."]},
        {"word": "bear", "meaning": "تحمل کردن", "sentences": ["I cannot bear this pain.", "She bears the cold well.", "He bears a heavy load."]},
        {"word": "beat", "meaning": "ضربت زدن", "sentences": ["He beat the drum.", "They beat the other team.", "Do not beat the dog."]},
        {"word": "beauty", "meaning": "زیبایی", "sentences": ["The beauty of the sunset.", "She has great beauty.", "I love the beauty of nature."]},
        {"word": "become", "meaning": "شدن", "sentences": ["He became a doctor.", "The weather became cold.", "She wants to become a teacher."]},
        {"word": "before", "meaning": "قبل از", "sentences": ["Wash your hands before eating.", "He arrived before me.", "I have seen this before."]},
        {"word": "beg", "meaning": "گدایی کردن", "sentences": ["He begs for money.", "Do not beg me.", "The dog begs for food."]},
        {"word": "begin", "meaning": "شروع کردن", "sentences": ["The class begins at 8.", "Let's begin the meeting.", "He began to cry."]},
        {"word": "behave", "meaning": "رفتار کردن", "sentences": ["Behave yourself!", "He behaved well.", "The kids behave nicely."]},
        {"word": "behind", "meaning": "پشت", "sentences": ["He is behind the door.", "The car is behind the house.", "Look behind you."]}
    ]
},
13: {
    "title": "Week 13",
    "words": [
        {"word": "belief", "meaning": "باور", "sentences": ["It is my belief.", "He has strong beliefs.", "Belief in yourself is important."]},
        {"word": "believe", "meaning": "باور کردن", "sentences": ["I believe you.", "She believes in fairies.", "Do you believe it?"]},
        {"word": "belong", "meaning": "تعلق داشتن", "sentences": ["This book belongs to me.", "He belongs to a club.", "They belong together."]},
        {"word": "beneath", "meaning": "زیر", "sentences": ["The cat is beneath the table.", "He sat beneath a tree.", "The fish swims beneath the water."]},
        {"word": "benefit", "meaning": "سود", "sentences": ["Exercise has many benefits.", "The benefit is clear.", "He got a benefit."]},
        {"word": "beside", "meaning": "کنار", "sentences": ["Sit beside me.", "The tree is beside the house.", "He stood beside her."]},
        {"word": "besides", "meaning": "علاوه بر", "sentences": ["Besides English, she speaks French.", "Besides, it is too late.", "I have no money besides this."]},
        {"word": "bet", "meaning": "شرط بستن", "sentences": ["I bet you he will win.", "He bet on the horse.", "Let's make a bet."]},
        {"word": "betray", "meaning": "خیانت کردن", "sentences": ["He betrayed his friend.", "Do not betray me.", "She betrayed our trust."]},
        {"word": "better", "meaning": "بهتر", "sentences": ["This is better.", "He is better today.", "Try to do better."]},
        {"word": "between", "meaning": "بین", "sentences": ["The ball is between the chairs.", "Divide it between you.", "There is a park between the two streets."]},
        {"word": "beyond", "meaning": "فراتر از", "sentences": ["The mountain is beyond the river.", "His skills are beyond mine.", "It is beyond my power."]},
        {"word": "bicycle", "meaning": "دوچرخه", "sentences": ["I ride a bicycle.", "The bicycle is red.", "He bought a new bicycle."]},
        {"word": "bill", "meaning": "صورت‌حساب", "sentences": ["Pay the bill, please.", "The bill is high.", "He got a bill."]},
        {"word": "bind", "meaning": "بستن", "sentences": ["Bind the rope.", "They bound his hands.", "The book is bound."]}
    ]
},
14: {
    "title": "Week 14",
    "words": [
        {"word": "biology", "meaning": "زیست‌شناسی", "sentences": ["I study biology.", "Biology is interesting.", "He teaches biology."]},
        {"word": "birth", "meaning": "تولد", "sentences": ["The birth of a baby.", "What is his birth date?", "She gave birth to a boy."]},
        {"word": "bite", "meaning": "گاز گرفتن", "sentences": ["The dog bit me.", "Do not bite your nails.", "The fish bites."]},
        {"word": "bitter", "meaning": "تلخ", "sentences": ["The coffee is bitter.", "Bitter chocolate.", "He felt bitter."]},
        {"word": "black", "meaning": "سیاه", "sentences": ["The cat is black.", "He wears a black coat.", "Black is a color."]},
        {"word": "blade", "meaning": "تیغه", "sentences": ["The blade is sharp.", "He cut with a blade.", "The knife blade is steel."]},
        {"word": "blame", "meaning": "سرزنش کردن", "sentences": ["Do not blame me.", "He blamed his friend.", "She blamed the weather."]},
        {"word": "blank", "meaning": "خالی", "sentences": ["The page is blank.", "Fill in the blank.", "My mind went blank."]},
        {"word": "blanket", "meaning": "پتو", "sentences": ["The blanket is warm.", "He covered with a blanket.", "Bring me a blanket."]},
        {"word": "blind", "meaning": "نابینا", "sentences": ["He is blind.", "The blind man has a dog.", "She was blind in one eye."]},
        {"word": "block", "meaning": "بلوک / مسدود کردن", "sentences": ["A block of wood.", "They blocked the road.", "The street is blocked."]},
        {"word": "blood", "meaning": "خون", "sentences": ["Blood is red.", "He lost blood.", "Blood carries oxygen."]},
        {"word": "blow", "meaning": "فوت کردن", "sentences": ["Blow out the candles.", "The wind blows.", "He blew the whistle."]},
        {"word": "blue", "meaning": "آبی", "sentences": ["The sky is blue.", "He wears a blue shirt.", "Blue is my favorite color."]},
        {"word": "board", "meaning": "تخته", "sentences": ["Write on the board.", "The board is clean.", "He walked on the wooden board."]}
    ]
15: {
    "title": "Week 15",
    "words": [
        {"word": "boast", "meaning": "فخرفروشی کردن", "sentences": ["He boasts about his car.", "Do not boast.", "She boasted of her success."]},
        {"word": "boat", "meaning": "قایق", "sentences": ["The boat is small.", "We sailed in a boat.", "The boat is on the lake."]},
        {"word": "body", "meaning": "بدن", "sentences": ["The body is strong.", "Exercise is good for the body.", "The human body is amazing."]},
        {"word": "boil", "meaning": "جوشیدن", "sentences": ["Boil the water.", "The soup is boiling.", "Water boils at 100°C."]},
        {"word": "bold", "meaning": "جسور", "sentences": ["He is a bold man.", "She made a bold move.", "Be bold and try."]},
        {"word": "bone", "meaning": "استخوان", "sentences": ["The bone is hard.", "He broke a bone.", "The dog has a bone."]},
        {"word": "book", "meaning": "کتاب", "sentences": ["I read a book.", "The book is new.", "She bought a book."]},
        {"word": "boot", "meaning": "چکمه", "sentences": ["Put on your boots.", "The boots are muddy.", "He wears black boots."]},
        {"word": "border", "meaning": "مرز", "sentences": ["The border is closed.", "They crossed the border.", "The river is the border."]},
        {"word": "bore", "meaning": "خسته کردن", "sentences": ["The movie bores me.", "He is a bore.", "Do not bore me with details."]},
        {"word": "borrow", "meaning": "قرض گرفتن", "sentences": ["Can I borrow your pen?", "He borrowed money.", "She borrows books."]},
        {"word": "boss", "meaning": "رئیس", "sentences": ["The boss is angry.", "He is my boss.", "The boss called me."]},
        {"word": "both", "meaning": "هر دو", "sentences": ["Both boys are here.", "I like both.", "Both of them came."]},
        {"word": "bother", "meaning": "اذیت کردن", "sentences": ["Do not bother me.", "He is a bother.", "The noise bothers me."]},
        {"word": "bottle", "meaning": "بطری", "sentences": ["The bottle is empty.", "Fill the bottle.", "A bottle of water."]}
    ]
},
16: {
    "title": "Week 16",
    "words": [
        {"word": "bottom", "meaning": "پایین", "sentences": ["The bottom is wet.", "Look at the bottom.", "The bottom of the page."]},
        {"word": "bounce", "meaning": "جهش کردن", "sentences": ["The ball bounces.", "He bounced the ball.", "The child bounced on the bed."]},
        {"word": "bound", "meaning": "محدود / مقید", "sentences": ["He is bound by law.", "The train is bound for Paris.", "It is bound to happen."]},
        {"word": "bow", "meaning": "تعظیم کردن", "sentences": ["Bow to the king.", "He bowed his head.", "The dancer bowed."]},
        {"word": "bowl", "meaning": "کاسه", "sentences": ["The bowl is full.", "A bowl of soup.", "Put the fruit in a bowl."]},
        {"word": "box", "meaning": "جعبه", "sentences": ["The box is heavy.", "Open the box.", "Put it in the box."]},
        {"word": "boy", "meaning": "پسر", "sentences": ["The boy is playing.", "He is a good boy.", "The boy runs."]},
        {"word": "brain", "meaning": "مغز", "sentences": ["The brain is important.", "He has a sharp brain.", "The brain controls the body."]},
        {"word": "branch", "meaning": "شاخه", "sentences": ["The branch is long.", "The bird sits on a branch.", "The bank has many branches."]},
        {"word": "brave", "meaning": "شجاع", "sentences": ["He is brave.", "The brave soldier fought.", "She was brave."]},
        {"word": "bread", "meaning": "نان", "sentences": ["I eat bread.", "The bread is fresh.", "Buy some bread."]},
        {"word": "break", "meaning": "شکستن", "sentences": ["Do not break the glass.", "He broke his leg.", "Let's take a break."]},
        {"word": "breakfast", "meaning": "صبحانه", "sentences": ["I eat breakfast at 8.", "Breakfast is ready.", "The breakfast is delicious."]},
        {"word": "breath", "meaning": "نفس", "sentences": ["Take a deep breath.", "He held his breath.", "The breath is cold."]},
        {"word": "breathe", "meaning": "نفس کشیدن", "sentences": ["Breathe slowly.", "He breathes deeply.", "It is hard to breathe here."]}
    ]
},
17: {
    "title": "Week 17",
    "words": [
        {"word": "brick", "meaning": "آجر", "sentences": ["The brick is red.", "The wall is made of bricks.", "He threw a brick."]},
        {"word": "bridge", "meaning": "پل", "sentences": ["The bridge is long.", "Cross the bridge.", "The bridge is old."]},
        {"word": "bright", "meaning": "روشن", "sentences": ["The sun is bright.", "She is a bright student.", "The room is bright."]},
        {"word": "bring", "meaning": "آوردن", "sentences": ["Bring me water.", "He brought a gift.", "Please bring the book."]},
        {"word": "broad", "meaning": "پهن", "sentences": ["The road is broad.", "He has broad shoulders.", "The river is broad."]},
        {"word": "broadcast", "meaning": "پخش کردن", "sentences": ["They broadcast the news.", "The game is broadcast live.", "The radio broadcast is clear."]},
        {"word": "broken", "meaning": "شکسته", "sentences": ["The cup is broken.", "He has a broken arm.", "The window is broken."]},
        {"word": "brother", "meaning": "برادر", "sentences": ["My brother is tall.", "He is my brother.", "Her brother plays football."]},
        {"word": "brown", "meaning": "قهوه‌ای", "sentences": ["The dog is brown.", "He wears brown shoes.", "Brown is a color."]},
        {"word": "brush", "meaning": "برس", "sentences": ["Brush your teeth.", "Use this brush.", "He brushed his hair."]},
        {"word": "build", "meaning": "ساختن", "sentences": ["They build a house.", "He built a wall.", "Let's build a treehouse."]},
        {"word": "building", "meaning": "ساختمان", "sentences": ["The building is tall.", "It is a big building.", "The building is new."]},
        {"word": "bullet", "meaning": "گلوله", "sentences": ["The bullet is fast.", "He found a bullet.", "The bullet hit the wall."]},
        {"word": "burn", "meaning": "سوزاندن", "sentences": ["Do not burn paper.", "The fire burns.", "He burned his hand."]},
        {"word": "burst", "meaning": "ترکیدن", "sentences": ["The balloon burst.", "He burst into tears.", "The pipe burst."]}
    ]
},
18: {
    "title": "Week 18",
    "words": [
        {"word": "bury", "meaning": "دفن کردن", "sentences": ["They bury the dead.", "He buried the treasure.", "Do not bury your head in the sand."]},
        {"word": "bus", "meaning": "اتوبوس", "sentences": ["I take the bus.", "The bus is late.", "The bus is full."]},
        {"word": "bush", "meaning": "بوته", "sentences": ["The bush is green.", "A bird is in the bush.", "He hid behind a bush."]},
        {"word": "business", "meaning": "کسب‌وکار", "sentences": ["He has a business.", "Business is good.", "She runs a business."]},
        {"word": "busy", "meaning": "مشغول", "sentences": ["I am busy.", "The street is busy.", "He is busy with work."]},
        {"word": "butter", "meaning": "کره", "sentences": ["I like butter.", "The butter is soft.", "Put butter on bread."]},
        {"word": "button", "meaning": "دکمه", "sentences": ["Press the button.", "The button is red.", "He lost a button."]},
        {"word": "buy", "meaning": "خریدن", "sentences": ["I buy food.", "She bought a dress.", "He buys a car."]},
        {"word": "by", "meaning": "توسط / کنار", "sentences": ["The book is by him.", "Sit by me.", "He goes to school by bus."]},
        {"word": "cabin", "meaning": "کلبه", "sentences": ["The cabin is small.", "They live in a cabin.", "The cabin is in the woods."]},
        {"word": "cable", "meaning": "کابل", "sentences": ["The cable is long.", "The cable is broken.", "Plug in the cable."]},
        {"word": "cake", "meaning": "کیک", "sentences": ["The cake is sweet.", "She baked a cake.", "I want a piece of cake."]},
        {"word": "calculate", "meaning": "محاسبه کردن", "sentences": ["Calculate the sum.", "He calculated the cost.", "Can you calculate it?"]},
        {"word": "calendar", "meaning": "تقویم", "sentences": ["Look at the calendar.", "The calendar is on the wall.", "I marked the date on the calendar."]},
        {"word": "call", "meaning": "صدا زدن / زنگ زدن", "sentences": ["Call me.", "He called his friend.", "She called the police."]}
    ]
},
19: {
    "title": "Week 19",
    "words": [
        {"word": "calm", "meaning": "آرام", "sentences": ["The sea is calm.", "Be calm.", "He stayed calm."]},
        {"word": "camera", "meaning": "دوربین", "sentences": ["Take the camera.", "The camera is new.", "He used a camera."]},
        {"word": "camp", "meaning": "اردوگاه", "sentences": ["We went to camp.", "The camp is near the lake.", "They slept in a camp."]},
        {"word": "can", "meaning": "توانستن / قوطی", "sentences": ["I can swim.", "Open the can.", "He can speak English."]},
        {"word": "cancel", "meaning": "لغو کردن", "sentences": ["Cancel the meeting.", "They canceled the trip.", "The event was canceled."]},
        {"word": "candle", "meaning": "شمع", "sentences": ["Light the candle.", "The candle is bright.", "She blew out the candle."]},
        {"word": "cap", "meaning": "کلاه", "sentences": ["He wears a cap.", "The cap is blue.", "Put on your cap."]},
        {"word": "capital", "meaning": "پایتخت / سرمایه", "sentences": ["Tehran is the capital.", "The capital is big.", "He has enough capital."]},
        {"word": "captain", "meaning": "کاپیتان", "sentences": ["The captain is brave.", "He is the captain.", "The captain led the team."]},
        {"word": "care", "meaning": "مراقبت", "sentences": ["Take care of yourself.", "He cares about you.", "She cares for the baby."]},
        {"word": "career", "meaning": "حرفه", "sentences": ["His career is important.", "She has a good career.", "He started a career in medicine."]},
        {"word": "careful", "meaning": "مواظب", "sentences": ["Be careful.", "He is careful with money.", "Drive carefully."]},
        {"word": "careless", "meaning": "بی‌احتیاط", "sentences": ["He is careless.", "Careless driving is dangerous.", "Do not be careless."]},
        {"word": "carpet", "meaning": "فرش", "sentences": ["The carpet is soft.", "Clean the carpet.", "The red carpet is beautiful."]},
        {"word": "carry", "meaning": "حمل کردن", "sentences": ["Carry the bag.", "He carried the box.", "She carries a baby."]}
    ]
},
20: {
    "title": "Week 20",
    "words": [
        {"word": "case", "meaning": "مورد / جعبه", "sentences": ["In this case, wait.", "Put it in the case.", "The case is closed."]},
        {"word": "castle", "meaning": "قلعه", "sentences": ["The castle is old.", "They visited a castle.", "The king lived in a castle."]},
        {"word": "catch", "meaning": "گرفتن", "sentences": ["Catch the ball.", "He caught a fish.", "She caught the bus."]},
        {"word": "cattle", "meaning": "گاوها", "sentences": ["The cattle are in the field.", "He keeps cattle.", "The cattle need water."]},
        {"word": "cause", "meaning": "سبب", "sentences": ["What caused the fire?", "Smoking causes cancer.", "The cause is unknown."]},
        {"word": "ceiling", "meaning": "سقف", "sentences": ["The ceiling is high.", "Look at the ceiling.", "The ceiling is white."]},
        {"word": "celebrate", "meaning": "جشن گرفتن", "sentences": ["We celebrate the new year.", "They celebrated his birthday.", "Let's celebrate!"]},
        {"word": "cell", "meaning": "سلول", "sentences": ["The cell is small.", "The body has many cells.", "The prison cell is dark."]},
        {"word": "center", "meaning": "مرکز", "sentences": ["The center of the city.", "Sit in the center.", "The center is busy."]},
        {"word": "century", "meaning": "قرن", "sentences": ["The 20th century.", "It is a new century.", "The church is a century old."]},
        {"word": "certain", "meaning": "مطمئن", "sentences": ["I am certain of it.", "He is certain to win.", "This is a certain fact."]},
        {"word": "chain", "meaning": "زنجیر", "sentences": ["The chain is strong.", "He broke the chain.", "A chain of mountains."]},
        {"word": "chair", "meaning": "صندلی", "sentences": ["Sit on the chair.", "The chair is old.", "Bring a chair."]},
        {"word": "chairman", "meaning": "رئیس", "sentences": ["The chairman spoke.", "He is the chairman.", "The chairman called the meeting."]},
        {"word": "chalk", "meaning": "گچ", "sentences": ["Write with chalk.", "The chalk is white.", "Pass me the chalk."]}
    ]
},
21: {
    "title": "Week 21",
    "words": [
        {"word": "challenge", "meaning": "چالش", "sentences": ["It is a big challenge.", "He accepted the challenge.", "The challenge is hard."]},
        {"word": "champion", "meaning": "قهرمان", "sentences": ["He is a champion.", "The champion won the game.", "She became a champion."]},
        {"word": "chance", "meaning": "شانس", "sentences": ["Give me a chance.", "He has a good chance.", "Take a chance."]},
        {"word": "change", "meaning": "تغییر", "sentences": ["Change your clothes.", "The weather changed.", "He changed his mind."]},
        {"word": "channel", "meaning": "کانال", "sentences": ["Change the channel.", "The channel is on TV.", "The water channel is long."]},
        {"word": "character", "meaning": "شخصیت", "sentences": ["He has a good character.", "The character in the story is brave.", "She is a strong character."]},
        {"word": "charge", "meaning": "شارژ / هزینه", "sentences": ["Charge your phone.", "The charge is high.", "He is in charge of the team."]},
        {"word": "charity", "meaning": "خیریه", "sentences": ["Give to charity.", "The charity helps the poor.", "He works for a charity."]},
        {"word": "charm", "meaning": "جذابیت", "sentences": ["She has a lot of charm.", "The village has charm.", "He charmed everyone."]},
        {"word": "chase", "meaning": "تعقیب کردن", "sentences": ["Chase the ball.", "The dog chased the cat.", "Do not chase him."]},
        {"word": "cheap", "meaning": "ارزان", "sentences": ["The shirt is cheap.", "Cheap food is not always good.", "He bought a cheap car."]},
        {"word": "cheat", "meaning": "تقلب کردن", "sentences": ["Do not cheat in the exam.", "He cheated his friend.", "It is cheating."]},
        {"word": "check", "meaning": "بررسی کردن", "sentences": ["Check your answer.", "He checked the door.", "Please check the bill."]},
        {"word": "cheek", "meaning": "گونه", "sentences": ["Her cheek is red.", "He kissed her cheek.", "Tears ran down his cheek."]},
        {"word": "cheer", "meaning": "تشویق کردن", "sentences": ["Cheer for the team.", "The crowd cheered.", "He cheered up."]}
    ]
22: {
    "title": "Week 22",
    "words": [
        {"word": "cheese", "meaning": "پنیر", "sentences": ["I like cheese.", "The cheese is fresh.", "Put cheese on bread."]},
        {"word": "chest", "meaning": "سینه", "sentences": ["He has a strong chest.", "Put it in the chest.", "The chest is full."]},
        {"word": "chicken", "meaning": "مرغ", "sentences": ["I eat chicken.", "The chicken is cooked.", "The chicken lays eggs."]},
        {"word": "chief", "meaning": "رئیس", "sentences": ["He is the chief.", "The chief of police came.", "The chief is very busy."]},
        {"word": "child", "meaning": "کودک", "sentences": ["The child is playing.", "She is a happy child.", "The child is lost."]},
        {"word": "chocolate", "meaning": "شکلات", "sentences": ["I love chocolate.", "The chocolate is sweet.", "Buy some chocolate."]},
        {"word": "choice", "meaning": "انتخاب", "sentences": ["You have a choice.", "Make your choice.", "This is a good choice."]},
        {"word": "choose", "meaning": "انتخاب کردن", "sentences": ["Choose a color.", "He chose the red one.", "Please choose."]},
        {"word": "church", "meaning": "کلیسا", "sentences": ["The church is old.", "We go to church.", "The church is quiet."]},
        {"word": "cigarette", "meaning": "سیگار", "sentences": ["He smokes cigarettes.", "Do not buy cigarettes.", "The cigarette is bad."]},
        {"word": "circle", "meaning": "دایره", "sentences": ["Draw a circle.", "The circle is round.", "They sat in a circle."]},
        {"word": "circus", "meaning": "سیرک", "sentences": ["The circus is fun.", "We went to the circus.", "The circus has clowns."]},
        {"word": "citizen", "meaning": "شهروند", "sentences": ["He is a citizen.", "Every citizen has rights.", "She is an American citizen."]},
        {"word": "city", "meaning": "شهر", "sentences": ["The city is big.", "I live in a city.", "The city is busy."]},
        {"word": "class", "meaning": "کلاس", "sentences": ["I have a class.", "The class is full.", "She is in the class."]}
    ]
},
23: {
    "title": "Week 23",
    "words": [
        {"word": "classroom", "meaning": "کلاس درس", "sentences": ["The classroom is clean.", "We are in the classroom.", "The classroom is big."]},
        {"word": "clean", "meaning": "تمیز", "sentences": ["The room is clean.", "Clean your hands.", "Keep the house clean."]},
        {"word": "clear", "meaning": "واضح", "sentences": ["The sky is clear.", "The answer is clear.", "The road is clear."]},
        {"word": "clerk", "meaning": "کارمند", "sentences": ["The clerk helped me.", "He works as a clerk.", "She is a bank clerk."]},
        {"word": "clever", "meaning": "باهوش", "sentences": ["He is clever.", "She is a clever girl.", "That is a clever idea."]},
        {"word": "click", "meaning": "کلیک کردن", "sentences": ["Click the button.", "I heard a click.", "Click on the link."]},
        {"word": "cliff", "meaning": "صخره", "sentences": ["The cliff is high.", "They climbed the cliff.", "Do not stand near the cliff."]},
        {"word": "climate", "meaning": "آب‌وهوا", "sentences": ["The climate is hot.", "The climate is changing.", "This city has a good climate."]},
        {"word": "climb", "meaning": "بالا رفتن", "sentences": ["Climb the tree.", "He climbed the mountain.", "The price climbed."]},
        {"word": "clock", "meaning": "ساعت", "sentences": ["The clock is on the wall.", "Look at the clock.", "The clock is slow."]},
        {"word": "close", "meaning": "بستن / نزدیک", "sentences": ["Close the door.", "The shop is close.", "He is a close friend."]},
        {"word": "cloth", "meaning": "پارچه", "sentences": ["The cloth is soft.", "Clean with a cloth.", "The cloth is red."]},
        {"word": "clothes", "meaning": "لباس‌ها", "sentences": ["Buy new clothes.", "Wash your clothes.", "The clothes are clean."]},
        {"word": "cloud", "meaning": "ابر", "sentences": ["The cloud is dark.", "There are clouds in the sky.", "A cloud covered the sun."]},
        {"word": "club", "meaning": "باشگاه", "sentences": ["He joined a club.", "The club is new.", "We meet at the club."]}
    ]
},
24: {
    "title": "Week 24",
    "words": [
        {"word": "coach", "meaning": "مربی", "sentences": ["The coach is good.", "The coach trained the team.", "He is a football coach."]},
        {"word": "coal", "meaning": "زغال سنگ", "sentences": ["Coal is black.", "They burn coal.", "The coal is heavy."]},
        {"word": "coast", "meaning": "ساحل", "sentences": ["The coast is beautiful.", "They live on the coast.", "The ship sailed along the coast."]},
        {"word": "coat", "meaning": "پالتو", "sentences": ["Put on your coat.", "The coat is warm.", "He wears a black coat."]},
        {"word": "coffee", "meaning": "قهوه", "sentences": ["I drink coffee.", "The coffee is hot.", "Make some coffee."]},
        {"word": "coin", "meaning": "سکه", "sentences": ["I found a coin.", "The coin is old.", "He gave me a coin."]},
        {"word": "cold", "meaning": "سرد", "sentences": ["The water is cold.", "I have a cold.", "It is cold today."]},
        {"word": "collar", "meaning": "یقه", "sentences": ["The collar is white.", "He fixed his collar.", "The shirt has a collar."]},
        {"word": "collect", "meaning": "جمع کردن", "sentences": ["I collect stamps.", "He collected money.", "Collect the books."]},
        {"word": "college", "meaning": "دانشکده", "sentences": ["She goes to college.", "The college is big.", "He studies at college."]},
        {"word": "color", "meaning": "رنگ", "sentences": ["What color is it?", "The color is bright.", "I like this color."]},
        {"word": "comb", "meaning": "شانه", "sentences": ["Use a comb.", "The comb is small.", "Comb your hair."]},
        {"word": "come", "meaning": "آمدن", "sentences": ["Come here.", "He came late.", "She comes from Iran."]},
        {"word": "comfort", "meaning": "راحتی", "sentences": ["The chair gives comfort.", "He lives in comfort.", "Your words give me comfort."]},
        {"word": "command", "meaning": "دستور", "sentences": ["Follow the command.", "He gave a command.", "The army obeyed the command."]}
    ]
},
25: {
    "title": "Week 25",
    "words": [
        {"word": "comment", "meaning": "نظر", "sentences": ["Write a comment.", "He made a comment.", "Your comment is helpful."]},
        {"word": "committee", "meaning": "کمیته", "sentences": ["The committee met.", "He is on the committee.", "The committee decided."]},
        {"word": "common", "meaning": "رایج", "sentences": ["It is common.", "This is a common mistake.", "Common sense is useful."]},
        {"word": "communicate", "meaning": "ارتباط برقرار کردن", "sentences": ["We communicate by email.", "They communicate well.", "Animals communicate too."]},
        {"word": "community", "meaning": "جامعه", "sentences": ["The community is small.", "He helps the community.", "The community center is new."]},
        {"word": "company", "meaning": "شرکت", "sentences": ["He works for a company.", "The company is big.", "She owns a company."]},
        {"word": "compare", "meaning": "مقایسه کردن", "sentences": ["Compare the two books.", "He compared prices.", "Do not compare yourself to others."]},
        {"word": "compete", "meaning": "رقابت کردن", "sentences": ["They compete in sports.", "He competes in races.", "She wants to compete."]},
        {"word": "complain", "meaning": "شکایت کردن", "sentences": ["Do not complain.", "He complained about the food.", "She complained to the manager."]},
        {"word": "complete", "meaning": "کامل", "sentences": ["The work is complete.", "Complete the form.", "He completed the task."]},
        {"word": "complex", "meaning": "پیچیده", "sentences": ["The problem is complex.", "It is a complex idea.", "This machine is complex."]},
        {"word": "computer", "meaning": "کامپیوتر", "sentences": ["I use a computer.", "The computer is new.", "He fixed the computer."]},
        {"word": "concentrate", "meaning": "تمرکز کردن", "sentences": ["Concentrate on your work.", "He cannot concentrate.", "She concentrated on the test."]},
        {"word": "concern", "meaning": "نگرانی", "sentences": ["It is a big concern.", "He has no concern.", "Her health is a concern."]},
        {"word": "conclude", "meaning": "نتیجه گرفتن", "sentences": ["We conclude the meeting.", "He concluded the speech.", "She concluded her work."]}
    ]
},
26: {
    "title": "Week 26",
    "words": [
        {"word": "condition", "meaning": "وضعیت", "sentences": ["The condition is good.", "He has a heart condition.", "The car is in bad condition."]},
        {"word": "confident", "meaning": "با اعتماد به نفس", "sentences": ["He is confident.", "She is confident of winning.", "Be confident."]},
        {"word": "confirm", "meaning": "تایید کردن", "sentences": ["Confirm the date.", "He confirmed the plan.", "Please confirm your email."]},
        {"word": "confuse", "meaning": "گیج کردن", "sentences": ["Do not confuse me.", "The words confuse him.", "She was confused."]},
        {"word": "congratulate", "meaning": "تبریک گفتن", "sentences": ["Congratulate the winner.", "They congratulated him.", "I congratulate you."]},
        {"word": "connect", "meaning": "وصل کردن", "sentences": ["Connect the cable.", "He connected the phone.", "The two roads connect."]},
        {"word": "consider", "meaning": "در نظر گرفتن", "sentences": ["Consider the options.", "He considered the offer.", "Please consider it."]},
        {"word": "contain", "meaning": "شامل بودن", "sentences": ["The box contains books.", "The bottle contains water.", "This contains sugar."]},
        {"word": "continue", "meaning": "ادامه دادن", "sentences": ["Continue the work.", "He continued the story.", "Let's continue."]},
        {"word": "control", "meaning": "کنترل کردن", "sentences": ["Control the dog.", "He controls the team.", "Keep the car in control."]},
        {"word": "convenient", "meaning": "راحت / مناسب", "sentences": ["The time is convenient.", "This is a convenient place.", "The store is convenient."]},
        {"word": "conversation", "meaning": "مکالمه", "sentences": ["We had a conversation.", "The conversation was short.", "He joined the conversation."]},
        {"word": "cook", "meaning": "آشپزی کردن", "sentences": ["Cook the rice.", "He cooks dinner.", "She cooked a meal."]},
        {"word": "cool", "meaning": "خنک", "sentences": ["The water is cool.", "The air is cool.", "Keep it cool."]},
        {"word": "copy", "meaning": "کپی", "sentences": ["Copy the page.", "Make a copy.", "He copied my idea."]}
    ]
},
27: {
    "title": "Week 27",
    "words": [
        {"word": "corn", "meaning": "ذرت", "sentences": ["Corn is yellow.", "We eat corn.", "The corn is sweet."]},
        {"word": "corner", "meaning": "گوشه", "sentences": ["The store is on the corner.", "Look at the corner.", "He stood in the corner."]},
        {"word": "correct", "meaning": "درست", "sentences": ["The answer is correct.", "Correct the mistake.", "She is correct."]},
        {"word": "cost", "meaning": "هزینه", "sentences": ["The cost is high.", "It costs $5.", "The trip costs a lot."]},
        {"word": "cotton", "meaning": "پنبه", "sentences": ["The shirt is cotton.", "Cotton is soft.", "They grow cotton."]},
        {"word": "cough", "meaning": "سرفه", "sentences": ["He has a cough.", "Cough loudly.", "I heard a cough."]},
        {"word": "count", "meaning": "شمردن", "sentences": ["Count the money.", "He counted ten books.", "Count to ten."]},
        {"word": "country", "meaning": "کشور", "sentences": ["Iran is my country.", "The country is big.", "He loves his country."]},
        {"word": "couple", "meaning": "جفت / زوج", "sentences": ["A couple of people came.", "The couple is happy.", "I bought a couple of books."]},
        {"word": "courage", "meaning": "شجاعت", "sentences": ["He has courage.", "It takes courage to speak.", "She showed courage."]},
        {"word": "course", "meaning": "دوره", "sentences": ["I take a course.", "The course is online.", "He finished the course."]},
        {"word": "court", "meaning": "دادگاه / زمین", "sentences": ["The court is big.", "They went to court.", "The tennis court is wet."]},
        {"word": "cousin", "meaning": "پسرعمو / دخترعمو", "sentences": ["My cousin lives here.", "He is my cousin.", "Her cousin is a teacher."]},
        {"word": "cover", "meaning": "پوشاندن", "sentences": ["Cover the food.", "The blanket covers the bed.", "Cover your mouth."]},
        {"word": "cow", "meaning": "گاو", "sentences": ["The cow gives milk.", "The cow is in the field.", "He has a cow."]}
    ]
},
28: {
    "title": "Week 28",
    "words": [
        {"word": "crack", "meaning": "ترک", "sentences": ["There is a crack in the wall.", "Do not crack the glass.", "The crack is small."]},
        {"word": "craft", "meaning": "صنعت دستی", "sentences": ["She makes a craft.", "The craft is beautiful.", "He loves craft work."]},
        {"word": "crash", "meaning": "تصادف", "sentences": ["There was a crash.", "The car crashed.", "I heard a crash."]},
        {"word": "crawl", "meaning": "خزیدن", "sentences": ["The baby crawls.", "The snake crawls.", "He crawled under the table."]},
        {"word": "crazy", "meaning": "دیوانه", "sentences": ["He is crazy.", "That is a crazy idea.", "Do not go crazy."]},
        {"word": "cream", "meaning": "خامه", "sentences": ["I like cream.", "The cream is fresh.", "Put cream in coffee."]},
        {"word": "create", "meaning": "خلق کردن", "sentences": ["Create a new plan.", "God created the world.", "He created a game."]},
        {"word": "creature", "meaning": "موجود", "sentences": ["The creature is small.", "A strange creature appeared.", "Animals are creatures."]},
        {"word": "credit", "meaning": "اعتبار", "sentences": ["Give him credit.", "He has good credit.", "I credit you."]},
        {"word": "crew", "meaning": "خدمه", "sentences": ["The crew is ready.", "The ship crew worked.", "The crew helped us."]},
        {"word": "crime", "meaning": "جرم", "sentences": ["Crime is bad.", "He committed a crime.", "The crime was solved."]},
        {"word": "crop", "meaning": "محصول", "sentences": ["The crop is good.", "Farmers grow crops.", "The crop failed."]},
        {"word": "cross", "meaning": "عبور کردن", "sentences": ["Cross the street.", "He crossed the road.", "The bridge crosses the river."]},
        {"word": "crowd", "meaning": "جمعیت", "sentences": ["The crowd is big.", "A crowd waited.", "He walked through the crowd."]},
        {"word": "crown", "meaning": "تاج", "sentences": ["The king wears a crown.", "The crown is gold.", "The crown is heavy."]}
    ]
29: {
    "title": "Week 29",
    "words": [
        {"word": "cruel", "meaning": "بی‌رحم", "sentences": ["Do not be cruel.", "The cruel man hurt the dog.", "That was cruel."]},
        {"word": "crush", "meaning": "له کردن", "sentences": ["Do not crush the box.", "The car crushed the can.", "He crushed the paper."]},
        {"word": "cry", "meaning": "گریه کردن", "sentences": ["The baby cries.", "Do not cry.", "She cried for help."]},
        {"word": "culture", "meaning": "فرهنگ", "sentences": ["Iranian culture is rich.", "I love this culture.", "Culture connects people."]},
        {"word": "cup", "meaning": "فنجان", "sentences": ["A cup of tea.", "The cup is hot.", "Give me a cup."]},
        {"word": "cure", "meaning": "درمان کردن", "sentences": ["The doctor cured him.", "This medicine cures colds.", "There is a cure for it."]},
        {"word": "curious", "meaning": "کنجکاو", "sentences": ["I am curious about it.", "The curious cat looked inside.", "She is a curious girl."]},
        {"word": "current", "meaning": "جاری", "sentences": ["The current is strong.", "The current news is bad.", "He swims against the current."]},
        {"word": "curtain", "meaning": "پرده", "sentences": ["Open the curtain.", "The curtain is blue.", "Draw the curtain."]},
        {"word": "curve", "meaning": "منحنی", "sentences": ["The road has a curve.", "Draw a curve.", "The curve is sharp."]},
        {"word": "custom", "meaning": "رسم", "sentences": ["It is a local custom.", "Every country has customs.", "It is a family custom."]},
        {"word": "customer", "meaning": "مشتری", "sentences": ["The customer is happy.", "He is a good customer.", "The customer paid."]},
        {"word": "cut", "meaning": "بریدن", "sentences": ["Cut the paper.", "He cut his finger.", "Cut the bread."]},
        {"word": "cycle", "meaning": "چرخه", "sentences": ["The water cycle is important.", "Life is a cycle.", "The cycle repeats."]},
        {"word": "daily", "meaning": "روزانه", "sentences": ["Daily exercise is good.", "He reads daily.", "The daily news is short."]}
    ]
},
30: {
    "title": "Week 30",
    "words": [
        {"word": "damage", "meaning": "آسیب", "sentences": ["The damage is big.", "The storm damaged the house.", "Do not damage the wall."]},
        {"word": "dance", "meaning": "رقصیدن", "sentences": ["They dance together.", "She danced beautifully.", "Let's dance."]},
        {"word": "danger", "meaning": "خطر", "sentences": ["There is danger here.", "The danger is big.", "He is in danger."]},
        {"word": "dangerous", "meaning": "خطرناک", "sentences": ["This road is dangerous.", "Snakes are dangerous.", "It is dangerous to swim here."]},
        {"word": "dare", "meaning": "جرئت داشتن", "sentences": ["I dare you.", "He does not dare to jump.", "She dared me."]},
        {"word": "dark", "meaning": "تاریک", "sentences": ["The night is dark.", "Turn on the light; it is dark.", "The dark room scared him."]},
        {"word": "date", "meaning": "تاریخ", "sentences": ["What is the date?", "The date is May 5.", "Let's set a date."]},
        {"word": "daughter", "meaning": "دختر", "sentences": ["My daughter is seven.", "His daughter is smart.", "She is their daughter."]},
        {"word": "day", "meaning": "روز", "sentences": ["It is a sunny day.", "Have a nice day.", "I work every day."]},
        {"word": "dead", "meaning": "مرده", "sentences": ["The plant is dead.", "He is dead.", "The battery is dead."]},
        {"word": "deal", "meaning": "معامله", "sentences": ["Let's make a deal.", "It is a big deal.", "He dealt the cards."]},
        {"word": "dear", "meaning": "عزیز", "sentences": ["Dear friend, hello!", "She is very dear to me.", "Thank you, my dear."]},
        {"word": "death", "meaning": "مرگ", "sentences": ["His death was sad.", "Death comes to all.", "The death of the plant was quick."]},
        {"word": "debate", "meaning": "بحث", "sentences": ["They had a debate.", "The debate was long.", "He joined the debate."]},
        {"word": "debt", "meaning": "بدهی", "sentences": ["He has a debt.", "Pay your debts.", "The debt is large."]}
    ]
},
31: {
    "title": "Week 31",
    "words": [
        {"word": "decade", "meaning": "دهه", "sentences": ["The last decade was fast.", "A decade is ten years.", "He lived here for a decade."]},
        {"word": "decide", "meaning": "تصمیم گرفتن", "sentences": ["I decide to go.", "He decided to stay.", "Let's decide now."]},
        {"word": "declare", "meaning": "اعلام کردن", "sentences": ["They declared war.", "He declared his love.", "The winner was declared."]},
        {"word": "decline", "meaning": "کاهش یافتن", "sentences": ["The price declined.", "His health declined.", "Sales decline in winter."]},
        {"word": "decorate", "meaning": "تزئین کردن", "sentences": ["Decorate the room.", "They decorated the tree.", "She decorated the cake."]},
        {"word": "deep", "meaning": "عمیق", "sentences": ["The river is deep.", "He fell into a deep sleep.", "The deep sea is dark."]},
        {"word": "deer", "meaning": "آهو", "sentences": ["The deer ran fast.", "A deer is in the forest.", "The deer is shy."]},
        {"word": "defeat", "meaning": "شکست دادن", "sentences": ["They defeated the enemy.", "The defeat was hard.", "He was defeated."]},
        {"word": "defend", "meaning": "دفاع کردن", "sentences": ["Defend your country.", "He defended his friend.", "She defends her rights."]},
        {"word": "define", "meaning": "تعریف کردن", "sentences": ["Define the word.", "Can you define it?", "He defined the problem."]},
        {"word": "degree", "meaning": "درجه", "sentences": ["It is 30 degrees.", "He has a degree in math.", "The temperature is high in degree."]},
        {"word": "delay", "meaning": "تاخیر", "sentences": ["The delay was long.", "Do not delay.", "The train was delayed."]},
        {"word": "delicate", "meaning": "ظریف", "sentences": ["The flower is delicate.", "Handle the delicate glass.", "She has delicate hands."]},
        {"word": "delight", "meaning": "لذت", "sentences": ["The gift was a delight.", "She laughed with delight.", "It is a delight to see you."]},
        {"word": "deliver", "meaning": "تحویل دادن", "sentences": ["Deliver the package.", "He delivered the letter.", "They deliver food."]}
    ]
},
32: {
    "title": "Week 32",
    "words": [
        {"word": "demand", "meaning": "تقاضا", "sentences": ["The demand is high.", "He demanded an answer.", "Supply and demand."]},
        {"word": "dentist", "meaning": "دندانپزشک", "sentences": ["The dentist checked my teeth.", "He is a dentist.", "Go to the dentist."]},
        {"word": "deny", "meaning": "انکار کردن", "sentences": ["Do not deny it.", "He denied the crime.", "She denied everything."]},
        {"word": "depend", "meaning": "بستگی داشتن", "sentences": ["It depends on you.", "We depend on water.", "Children depend on parents."]},
        {"word": "describe", "meaning": "توصیف کردن", "sentences": ["Describe the picture.", "He described the place.", "Can you describe it?"]},
        {"word": "desert", "meaning": "بیابان", "sentences": ["The desert is hot.", "They crossed the desert.", "The desert is dry."]},
        {"word": "design", "meaning": "طراحی", "sentences": ["I like the design.", "He designed the house.", "The design is modern."]},
        {"word": "desire", "meaning": "تمایل", "sentences": ["He has a desire to learn.", "It is my desire.", "She desired success."]},
        {"word": "desk", "meaning": "میز", "sentences": ["The desk is wooden.", "Put it on the desk.", "He sits at the desk."]},
        {"word": "despair", "meaning": "ناامیدی", "sentences": ["Do not fall into despair.", "He was in despair.", "She cried in despair."]},
        {"word": "desperate", "meaning": "مضطر", "sentences": ["He is desperate for money.", "She was desperate.", "The situation is desperate."]},
        {"word": "despite", "meaning": "با وجود", "sentences": ["Despite the rain, we went.", "He smiled despite the pain.", "Despite being tired, she worked."]},
        {"word": "destroy", "meaning": "نابود کردن", "sentences": ["Do not destroy the books.", "The fire destroyed the house.", "The storm destroyed the crops."]},
        {"word": "detail", "meaning": "جزئیات", "sentences": ["Tell me the details.", "The detail is important.", "He explained in detail."]},
        {"word": "develop", "meaning": "توسعه دادن", "sentences": ["Develop a plan.", "He developed a skill.", "They develop the city."]}
    ]
},
33: {
    "title": "Week 33",
    "words": [
        {"word": "device", "meaning": "دستگاه", "sentences": ["This device is useful.", "The device is small.", "He invented a device."]},
        {"word": "devote", "meaning": "وقف کردن", "sentences": ["Devote time to study.", "She devoted her life to art.", "He devotes himself to work."]},
        {"word": "diamond", "meaning": "الماس", "sentences": ["The diamond is expensive.", "She wears a diamond ring.", "The diamond shines."]},
        {"word": "dictionary", "meaning": "فرهنگ لغت", "sentences": ["Use a dictionary.", "The dictionary is big.", "Check the dictionary."]},
        {"word": "die", "meaning": "مردن", "sentences": ["The flower died.", "He died last year.", "Do not let the fire die."]},
        {"word": "diet", "meaning": "رژیم غذایی", "sentences": ["A healthy diet is good.", "She is on a diet.", "Change your diet."]},
        {"word": "difference", "meaning": "تفاوت", "sentences": ["What is the difference?", "There is a difference.", "I see the difference."]},
        {"word": "different", "meaning": "متفاوت", "sentences": ["These are different.", "He is different.", "Try a different way."]},
        {"word": "difficult", "meaning": "سخت", "sentences": ["This is difficult.", "The test is difficult.", "It is difficult to say."]},
        {"word": "dig", "meaning": "کندن", "sentences": ["Dig a hole.", "The dog digs.", "He dug in the garden."]},
        {"word": "dinner", "meaning": "شام", "sentences": ["Dinner is ready.", "We eat dinner at 8.", "Come for dinner."]},
        {"word": "direct", "meaning": "مستقیم", "sentences": ["Go direct.", "He gave direct orders.", "The direct flight is fast."]},
        {"word": "direction", "meaning": "جهت", "sentences": ["What is the direction?", "Follow this direction.", "The wind changed direction."]},
        {"word": "dirt", "meaning": "خاک", "sentences": ["Wash the dirt off.", "The dirt is on the floor.", "Dirt is bad for health."]},
        {"word": "dirty", "meaning": "کثیف", "sentences": ["His hands are dirty.", "Do not wear dirty clothes.", "The room is dirty."]}
    ]
},
34: {
    "title": "Week 34",
    "words": [
        {"word": "disagree", "meaning": "مخالفت کردن", "sentences": ["I disagree with you.", "They disagree about the plan.", "He disagreed."]},
        {"word": "disappear", "meaning": "ناپدید شدن", "sentences": ["The sun disappeared.", "He disappeared quickly.", "The money disappeared."]},
        {"word": "disappoint", "meaning": "ناامید کردن", "sentences": ["Do not disappoint me.", "The result disappointed him.", "She was disappointed."]},
        {"word": "disaster", "meaning": "فاجعه", "sentences": ["The disaster was terrible.", "A natural disaster struck.", "The flood was a disaster."]},
        {"word": "discipline", "meaning": "انضباط", "sentences": ["Discipline is important.", "The school has discipline.", "He has self-discipline."]},
        {"word": "discount", "meaning": "تخفیف", "sentences": ["There is a discount.", "I got a discount.", "The discount is 20%."]},
        {"word": "discover", "meaning": "کشف کردن", "sentences": ["He discovered a new star.", "She discovered the truth.", "They discovered gold."]},
        {"word": "discuss", "meaning": "بحث کردن", "sentences": ["Let's discuss the plan.", "They discussed the problem.", "We need to discuss it."]},
        {"word": "disease", "meaning": "بیماری", "sentences": ["The disease is serious.", "He has a disease.", "The disease spread fast."]},
        {"word": "disgust", "meaning": "انزجار", "sentences": ["The smell caused disgust.", "He looked with disgust.", "It was a disgust."]},
        {"word": "dish", "meaning": "بشقاب / غذا", "sentences": ["The dish is clean.", "This dish is delicious.", "Wash the dishes."]},
        {"word": "dismiss", "meaning": "اخراج کردن", "sentences": ["They dismissed him.", "He was dismissed from work.", "Do not dismiss the idea."]},
        {"word": "distance", "meaning": "فاصله", "sentences": ["The distance is long.", "Keep your distance.", "What is the distance?"]},
        {"word": "distant", "meaning": "دور", "sentences": ["The distant mountain is high.", "He lives in a distant city.", "The sound was distant."]},
        {"word": "distribute", "meaning": "توزیع کردن", "sentences": ["Distribute the food.", "They distributed the books.", "He distributed the money."]}
    ]
},
35: {
    "title": "Week 35",
    "words": [
        {"word": "district", "meaning": "منطقه", "sentences": ["This district is quiet.", "He lives in this district.", "The district is big."]},
        {"word": "disturb", "meaning": "مزاحم شدن", "sentences": ["Do not disturb me.", "The noise disturbed him.", "Please don't disturb."]},
        {"word": "divide", "meaning": "تقسیم کردن", "sentences": ["Divide the cake.", "They divided the money.", "Divide it into two parts."]},
        {"word": "division", "meaning": "بخش", "sentences": ["The division is clear.", "He works in that division.", "The division of labor is important."]},
        {"word": "double", "meaning": "دو برابر", "sentences": ["Double the amount.", "The price is double.", "He has double the work."]},
        {"word": "doubt", "meaning": "شک", "sentences": ["I have no doubt.", "There is doubt about it.", "Do not doubt yourself."]},
        {"word": "down", "meaning": "پایین", "sentences": ["Look down.", "He went down the stairs.", "Sit down."]},
        {"word": "dozen", "meaning": "دوجین", "sentences": ["A dozen eggs.", "I bought a dozen.", "He needs two dozen."]},
        {"word": "drag", "meaning": "کشیدن", "sentences": ["Drag the box.", "He dragged the chair.", "Do not drag your feet."]},
        {"word": "drama", "meaning": "درام", "sentences": ["I like drama.", "The drama was exciting.", "She studies drama."]},
        {"word": "dramatic", "meaning": "دراماتیک", "sentences": ["The change was dramatic.", "The scene was dramatic.", "His speech was dramatic."]},
        {"word": "draw", "meaning": "کشیدن", "sentences": ["Draw a picture.", "He drew a line.", "I draw every day."]},
        {"word": "dream", "meaning": "رویا", "sentences": ["I had a dream.", "Her dream is to travel.", "He dreams of success."]},
        {"word": "dress", "meaning": "لباس", "sentences": ["She wore a red dress.", "The dress is new.", "He dressed quickly."]},
        {"word": "drink", "meaning": "نوشیدن", "sentences": ["I drink water.", "Drink some tea.", "He drank the juice."]}
    ]
    36: {
        "title": "Week 36",
        "words": [
            {"word": "drive", "meaning": "رانندگی کردن", "sentences": ["I drive a car.", "She drives fast.", "He drove to work."]},
            {"word": "drop", "meaning": "انداختن", "sentences": ["Do not drop the glass.", "He dropped the ball.", "She dropped her keys."]},
            {"word": "drug", "meaning": "دارو", "sentences": ["The drug is new.", "He takes a drug.", "Drug abuse is bad."]},
            {"word": "dry", "meaning": "خشک", "sentences": ["The shirt is dry.", "The weather is dry.", "Dry your hands."]},
            {"word": "due", "meaning": "سررسید", "sentences": ["The bill is due.", "The train is due at 5.", "The homework is due tomorrow."]},
            {"word": "dull", "meaning": "کسل‌کننده", "sentences": ["The movie is dull.", "The knife is dull.", "The day was dull."]},
            {"word": "during", "meaning": "در طول", "sentences": ["During the trip, it rained.", "He slept during the movie.", "During the summer, we swim."]},
            {"word": "dust", "meaning": "گرد و خاک", "sentences": ["The dust is everywhere.", "Clean the dust.", "He dusted the shelf."]},
            {"word": "duty", "meaning": "وظیفه", "sentences": ["It is my duty.", "The duty is clear.", "He did his duty."]},
            {"word": "dwell", "meaning": "سکونت داشتن", "sentences": ["They dwell in the city.", "He dwells on the past.", "Birds dwell in trees."]},
            {"word": "eager", "meaning": "مشتاق", "sentences": ["He is eager to learn.", "She is eager for success.", "The kids are eager to play."]},
            {"word": "earn", "meaning": "کسب کردن", "sentences": ["He earns money.", "She earned respect.", "I earn a living."]},
            {"word": "ease", "meaning": "راحتی", "sentences": ["He lives with ease.", "The task was done with ease.", "She passed the test with ease."]},
            {"word": "east", "meaning": "شرق", "sentences": ["The sun rises in the east.", "They live in the east.", "The east side is quiet."]},
            {"word": "easy", "meaning": "آسان", "sentences": ["The test is easy.", "It is an easy question.", "Take it easy."]}
        ]
    },
    37: {
        "title": "Week 37",
        "words": [
            {"word": "eat", "meaning": "خوردن", "sentences": ["I eat breakfast.", "Eat your food.", "He ate the apple."]},
            {"word": "echo", "meaning": "پژواک", "sentences": ["I heard an echo.", "The echo was loud.", "The sound echoed."]},
            {"word": "economy", "meaning": "اقتصاد", "sentences": ["The economy is growing.", "The economy is strong.", "He studies economy."]},
            {"word": "edge", "meaning": "لبه", "sentences": ["The edge is sharp.", "He sat on the edge.", "The knife has an edge."]},
            {"word": "educate", "meaning": "آموزش دادن", "sentences": ["Schools educate children.", "He was educated abroad.", "She educates the public."]},
            {"word": "effect", "meaning": "اثر", "sentences": ["The effect is clear.", "It had a good effect.", "What is the effect?"]},
            {"word": "effort", "meaning": "تلاش", "sentences": ["Make an effort.", "His effort paid off.", "It was a good effort."]},
            {"word": "egg", "meaning": "تخم مرغ", "sentences": ["I eat an egg.", "The egg is fresh.", "She boiled an egg."]},
            {"word": "either", "meaning": "یا", "sentences": ["Either you or me.", "Either way is fine.", "I don't like either."]},
            {"word": "elder", "meaning": "مسن‌تر", "sentences": ["My elder brother is here.", "The elder man is wise.", "She is the elder sister."]},
            {"word": "elect", "meaning": "انتخاب کردن", "sentences": ["They elected a president.", "He was elected leader.", "She elected to stay."]},
            {"word": "electric", "meaning": "برقی", "sentences": ["The electric car is new.", "He uses an electric shaver.", "The electric wire is dangerous."]},
            {"word": "element", "meaning": "عنصر", "sentences": ["Water has two elements.", "It is a key element.", "The element is rare."]},
            {"word": "else", "meaning": "دیگر", "sentences": ["What else do you want?", "Someone else called.", "Anything else?"]},
            {"word": "embarrass", "meaning": "خجالت‌زده کردن", "sentences": ["Do not embarrass me.", "She was embarrassed.", "The mistake embarrassed him."]}
        ]
    },
    38: {
        "title": "Week 38",
        "words": [
            {"word": "emerge", "meaning": "ظاهر شدن", "sentences": ["The sun emerged.", "He emerged from the room.", "A new idea emerged."]},
            {"word": "emergency", "meaning": "اضطرار", "sentences": ["It is an emergency.", "Call the emergency number.", "The emergency exit is here."]},
            {"word": "emotion", "meaning": "احساس", "sentences": ["He showed emotion.", "Her emotion was clear.", "Love is an emotion."]},
            {"word": "employ", "meaning": "استخدام کردن", "sentences": ["The company employs many people.", "He is employed here.", "She employs a maid."]},
            {"word": "empty", "meaning": "خالی", "sentences": ["The bottle is empty.", "The room is empty.", "Empty the box."]},
            {"word": "enable", "meaning": "قادر کردن", "sentences": ["This tool enables writing.", "The money enabled him to travel.", "It enables faster work."]},
            {"word": "encourage", "meaning": "تشویق کردن", "sentences": ["Encourage your friends.", "The teacher encouraged him.", "She encouraged me to try."]},
            {"word": "end", "meaning": "پایان", "sentences": ["The end is near.", "The movie ended.", "At the end of the day."]},
            {"word": "enemy", "meaning": "دشمن", "sentences": ["He has no enemies.", "The enemy attacked.", "They are enemies."]},
            {"word": "energy", "meaning": "انرژی", "sentences": ["He has a lot of energy.", "Solar energy is clean.", "The energy is low."]},
            {"word": "engage", "meaning": "مشغول کردن", "sentences": ["He engaged in the work.", "She engaged the audience.", "They were engaged."]},
            {"word": "engine", "meaning": "موتور", "sentences": ["The engine is loud.", "The car engine failed.", "Start the engine."]},
            {"word": "enjoy", "meaning": "لذت بردن", "sentences": ["I enjoy reading.", "She enjoyed the party.", "Enjoy your meal!"]},
            {"word": "enough", "meaning": "کافی", "sentences": ["We have enough food.", "It is enough.", "Enough time has passed."]},
            {"word": "enter", "meaning": "وارد شدن", "sentences": ["Enter the room.", "He entered the building.", "Do not enter."]}
        ]
    },
    39: {
        "title": "Week 39",
        "words": [
            {"word": "entire", "meaning": "کامل", "sentences": ["The entire class was silent.", "He read the entire book.", "The entire city is clean."]},
            {"word": "entrance", "meaning": "ورودی", "sentences": ["The entrance is on the left.", "Wait at the entrance.", "The entrance is closed."]},
            {"word": "envelope", "meaning": "پاکت نامه", "sentences": ["Put it in the envelope.", "The envelope is sealed.", "I opened the envelope."]},
            {"word": "environment", "meaning": "محیط زیست", "sentences": ["Protect the environment.", "The environment is clean.", "A safe environment is important."]},
            {"word": "equal", "meaning": "برابر", "sentences": ["They are equal.", "Two plus two is equal to four.", "All people are equal."]},
            {"word": "equipment", "meaning": "تجهیزات", "sentences": ["The equipment is new.", "We need more equipment.", "The lab equipment is expensive."]},
            {"word": "erase", "meaning": "پاک کردن", "sentences": ["Erase the board.", "He erased the mistake.", "Do not erase it."]},
            {"word": "error", "meaning": "خطا", "sentences": ["There is an error.", "The error was small.", "Correct the error."]},
            {"word": "escape", "meaning": "فرار کردن", "sentences": ["He escaped from prison.", "They escaped the fire.", "The bird escaped."]},
            {"word": "especially", "meaning": "مخصوصاً", "sentences": ["I love fruit, especially apples.", "Especially in winter, it is cold.", "He is good at math, especially geometry."]},
            {"word": "essay", "meaning": "مقاله", "sentences": ["I wrote an essay.", "The essay is long.", "She read the essay."]},
            {"word": "essential", "meaning": "ضروری", "sentences": ["Water is essential.", "It is an essential part.", "Books are essential for learning."]},
            {"word": "establish", "meaning": "تاسیس کردن", "sentences": ["They established a school.", "He established a business.", "The city was established in 1900."]},
            {"word": "estimate", "meaning": "تخمین زدن", "sentences": ["Estimate the cost.", "He estimated the time.", "The estimate was low."]},
            {"word": "even", "meaning": "حتی / مساوی", "sentences": ["Even a child can do it.", "The numbers are even.", "It was even worse."]}
        ]
    },
    40: {
        "title": "Week 40",
        "words": [
            {"word": "evening", "meaning": "عصر", "sentences": ["Good evening!", "We meet in the evening.", "The evening is cool."]},
            {"word": "event", "meaning": "رویداد", "sentences": ["The event was big.", "It is a special event.", "The event starts at 5."]},
            {"word": "ever", "meaning": "هرگز", "sentences": ["Have you ever been there?", "It is the best ever.", "If ever needed, call me."]},
            {"word": "every", "meaning": "هر", "sentences": ["Every day is good.", "Every student passed.", "Every book is useful."]},
            {"word": "evidence", "meaning": "شواهد", "sentences": ["The evidence is clear.", "He gave evidence.", "There is no evidence."]},
            {"word": "exact", "meaning": "دقیق", "sentences": ["The exact time is 5:00.", "This is the exact word.", "Give me the exact number."]},
            {"word": "examine", "meaning": "معاینه کردن", "sentences": ["The doctor examined him.", "Examine the paper.", "He examined the evidence."]},
            {"word": "example", "meaning": "مثال", "sentences": ["Give me an example.", "For example, this is good.", "This is a good example."]},
            {"word": "exceed", "meaning": "فراتر رفتن", "sentences": ["Do not exceed the limit.", "The price exceeded my budget.", "His skill exceeds mine."]},
            {"word": "excellent", "meaning": "عالی", "sentences": ["The food is excellent.", "She did an excellent job.", "This is an excellent idea."]},
            {"word": "except", "meaning": "به جز", "sentences": ["Everyone came except him.", "I like all except that.", "Except for the rain, it was fun."]},
            {"word": "exchange", "meaning": "تبادل", "sentences": ["They exchanged gifts.", "We can exchange numbers.", "Exchange the old for new."]},
            {"word": "excite", "meaning": "هیجان‌زده کردن", "sentences": ["The news excited us.", "The game excites the fans.", "She was excited."]},
            {"word": "excuse", "meaning": "بهانه", "sentences": ["That is no excuse.", "Excuse me!", "He made an excuse."]},
            {"word": "exercise", "meaning": "ورزش", "sentences": ["Exercise is good for health.", "I do exercise every day.", "The exercise is easy."]}
        ]
    },
    41: {
        "title": "Week 41",
        "words": [
            {"word": "exist", "meaning": "وجود داشتن", "sentences": ["Dragons do not exist.", "The problem exists.", "Does life exist on Mars?"]},
            {"word": "exit", "meaning": "خروج", "sentences": ["The exit is on the right.", "Use the emergency exit.", "He exited the room."]},
            {"word": "expand", "meaning": "گسترش دادن", "sentences": ["The company expanded.", "Heat expands metal.", "They expanded the house."]},
            {"word": "expect", "meaning": "انتظار داشتن", "sentences": ["I expect you at 5.", "We expect good results.", "He expects too much."]},
            {"word": "expensive", "meaning": "گران", "sentences": ["The car is expensive.", "This is an expensive watch.", "It is too expensive."]},
            {"word": "experience", "meaning": "تجربه", "sentences": ["He has experience.", "It was a great experience.", "She has no experience."]},
            {"word": "experiment", "meaning": "آزمایش", "sentences": ["We did an experiment.", "The experiment failed.", "The science experiment is fun."]},
            {"word": "expert", "meaning": "متخصص", "sentences": ["He is an expert.", "The expert gave advice.", "She is a computer expert."]},
            {"word": "explain", "meaning": "توضیح دادن", "sentences": ["Explain the rule.", "He explained the problem.", "Can you explain it?"]},
            {"word": "explore", "meaning": "کاوش کردن", "sentences": ["They explored the cave.", "Let's explore the city.", "He explored new ideas."]},
            {"word": "export", "meaning": "صادر کردن", "sentences": ["They export oil.", "The country exports fruit.", "Export is important."]},
            {"word": "expose", "meaning": "در معرض قرار دادن", "sentences": ["Do not expose the film.", "The sun exposed the truth.", "He was exposed to danger."]},
            {"word": "express", "meaning": "بیان کردن", "sentences": ["Express your opinion.", "He expressed his thanks.", "The train is express."]},
            {"word": "extend", "meaning": "گسترش دادن", "sentences": ["Extend the deadline.", "They extended the road.", "The meeting was extended."]},
            {"word": "extra", "meaning": "اضافی", "sentences": ["I need extra time.", "There is extra food.", "He has an extra pen."]}
        ]
    },
    42: {
        "title": "Week 42",
        "words": [
            {"word": "extreme", "meaning": "افراطی", "sentences": ["The extreme heat is dangerous.", "He has extreme views.", "In extreme cases, call a doctor."]},
            {"word": "eye", "meaning": "چشم", "sentences": ["My eye hurts.", "Look into my eyes.", "She has blue eyes."]},
            {"word": "face", "meaning": "صورت / روبرو شدن", "sentences": ["Wash your face.", "He faced the problem.", "The building faces the park."]},
            {"word": "fact", "meaning": "واقعیت", "sentences": ["It is a fact.", "The fact is clear.", "In fact, he is right."]},
            {"word": "factor", "meaning": "عامل", "sentences": ["Money is a factor.", "Time is an important factor.", "Weather is a factor in the game."]},
            {"word": "fade", "meaning": "محو شدن", "sentences": ["The color faded.", "The sound faded away.", "His memory faded."]},
            {"word": "fail", "meaning": "شکست خوردن", "sentences": ["He failed the test.", "Do not fail.", "The plan failed."]},
            {"word": "fair", "meaning": "منصفانه", "sentences": ["The game was fair.", "He is a fair man.", "That is not fair."]},
            {"word": "faith", "meaning": "ایمان", "sentences": ["Have faith in yourself.", "She has strong faith.", "His faith is important."]},
            {"word": "fall", "meaning": "افتادن", "sentences": ["Do not fall.", "He fell down.", "The leaves fall in autumn."]},
            {"word": "false", "meaning": "نادرست", "sentences": ["The answer is false.", "That is a false idea.", "True or false?"]},
            {"word": "fame", "meaning": "شهرت", "sentences": ["He wants fame.", "Fame is not everything.", "She achieved fame."]},
            {"word": "familiar", "meaning": "آشنا", "sentences": ["The face is familiar.", "I am familiar with the place.", "The song is familiar."]},
            {"word": "family", "meaning": "خانواده", "sentences": ["My family is big.", "I love my family.", "The family lives here."]},
            {"word": "famous", "meaning": "معروف", "sentences": ["He is famous.", "The city is famous for food.", "She is a famous singer."]}
        ]
    }
}
