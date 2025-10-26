answer1=input("Собака короткошерстной породы?").lower()
if answer1=="да":
    answer2=input("Рост собаки менее 50 см?").lower()
    if answer2=="да":
        answer3=input("У собаки короткий хвост?").lower()
        if answer3=="да":
            print("английский бульдог")
        else:
            answer4=input("У собаки длинные уши?").lower()
            if answer4=="да":
                print("гончая")
            else:
                answer5=input("У собаки короткое тело?").lower()
                if answer5=="да":
                    print("мопс")
                else:
                    print("чихуахуа")
    else:
        answer3=input("Собака весит более 50кг?").lower()
        if answer3=="да":
            print("датский дог")
        else:
                print("фоксхаунд")
else:
    answer2=input("Рост собаки менее 50 см?").lower()
    if answer2=="да":
        answer3=input("У собаки доброжелательеый характер?").lower()
        if answer3=="да":
            print("кокер-спаниэль")
        else:
            print("ирландский сеттер")
    else:
        answer3=input("У собаки рост менее 70 см?").lower()
        if answer3=="да":
            answer4=input("У собаки длинные уши?").lower()
            if answer4=="да":
                print("большой вандейский грифон")
            else:
                print("колли")
        else:
            answer4=input("Окрас рыжий с белыми отметинами?").lower()
            if answer4=="да":
                print("сенбернар")
            else:
                answer5=input("Белоснежный окрас?").lower()
                if answer5=="да":
                    print("ирландский волкодав")
                else:
                    print("ньюфаундленд")

