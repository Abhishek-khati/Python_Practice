import random
print("=====WELCOME TO THE FAKE NEWS GENERATOR=====")
categories={
    'politics':{
        "objects":['election','government','senate','democracy'],
        'action': ['vote','campaign','debate','legislate'],
        'places': ['capitol','embassy','parliament','courthouse']
    },
    'sports':{
        'objects':['football','basketball','trophy','stadium'],
        'action':['score','defend','coach','train'],
        'places':['arena','gymnasium','stadium','field']
    },
    'technology':{
        'objects':['computer','smartphone','software','hardware'],
        'action':['program','debug','compile','upload'],
        'places':['lab','office','datacenter','workshop']   },
    'entertainment':{
        'objects':['movie','concert','theater','album'],
        'action':['perform','direct','produce','act'],
        'places':['studio','cinema','stadium','theater']    },
    'health':{
        'objects':['medicine','hospital','vaccine','surgery'],  
        'action':['treat','diagnose','heal','operate'],
        'places':['clinic','pharmacy','hospital','laboratory']},
    'education':{
        'objects':['textbook','notebook','library','classroom'],
        'action':['study','teach','learn','research'],
        'places':['school','university','campus','laboratory'] }
    }  
def generate_fake_news(cat):
    data=categories[cat]
    obj=random.choice(data['objects'])
    act=random.choice(data['action'])
    pla=random.choice(data['places'])
    news=f"{obj} {act} in {pla}"
    return news


while True:
    print("Available categories",list(categories.keys()))
    category=input("Choose a category:or exit ").lower().strip()
    if category=="exit":
        break
    if category in categories:
        print(generate_fake_news(category))
    else:
        print("enter a valid category")
        pass
print("Thanks for generating fake news>!,have a nice day")