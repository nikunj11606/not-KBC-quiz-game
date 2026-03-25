import csv
import requests
from tabulate import tabulate as tb
import sys
import random

def main():  # This function will manage initialization of game
    while True:
        title = tb([["Welcome to NOT KBC"]], tablefmt='rounded_outline')
        for line in title.splitlines():
            print(f'\t\t{line}')

        # print("1.Play game")
        # print("2.Leaderboard")
        # print("3.Exit game")
        print(tb([['1.', 'Play game'], ['2.', 'Leaderboard'], ['3.', 'Exit game']], tablefmt='rounded_grid'))
        try:
            option = int(input("Choose option: "))

            if option not in [1, 2, 3]:
                raise ValueError

            match option:
                case 1:
                    player_name = input("Enter your name: ").title()
                    questions = get_questions()
                    score = game(questions)
                    leaderboard(player_name, score)
                    print('\n')
                case 2:
                    show_leaderboard()
                    print('\n')
                case 3:
                    end = tb([["Thank you for playing NOT KBC"]], tablefmt='rounded_outline')
                    for line in end.splitlines():
                        print(f'\t\t{line}')
                    sys.exit()
        except ValueError:
            print("-----*------Invalid Input-----*------\n-----*------Choose option between 1 to 3-----*------")
            pass


def filter_que_ans(difficulty, number, categories):
    """
    This Function will automatically call API for given difficulty and number to get json and
    filters questions and answers from that json file.
    :param categories: it will help generate questions from specific categories
    :param difficulty: 'Easy' or 'Medium' or 'Hard'
    :param number: any positive integer
    :return: list of dictionaries of questions and answers
    """
    url = f"https://the-trivia-api.com/api/questions?limit={number}&difficulty={difficulty}&categories={categories}&regions=IN"
    r = requests.get(url)
    response = r.json()
    que_ans = []
    for i in range(len(response)):
        data = response[i]

        options = data['incorrectAnswers'].copy()
        options.append(data['correctAnswer'])
        random.shuffle(options)
        alpha = ['A', 'B', 'C', 'D']
        formatted_que = {
            'question': data['question'],
            'answer': data['correctAnswer'],
            'options': dict(zip(alpha, options))
        }
        que_ans.append(formatted_que)
    return que_ans


def get_questions():  # Fetches questions from API of opentdb.com
    while True:
        # "music" "sport_and_leisure" "film_and_tv" "arts_and_literature"
        # "history" "society_and_culture" "science" "geography" "food_and_drink" "general_knowledge"
        categories = {
            1: 'music', 2: 'sport_and_leisure', 3: 'film_and_tv', 4: 'arts_and_literature', 5: 'history',
            6: 'society_and_culture', 7: 'science', 8: 'geography', 9: 'food_and_drink', 10: 'general_knowledge'
        }

        category_list = [f"{num}. {category}" for num, category in categories.items()]
        tabular_list = [category_list[i:i + 5] for i in range(0, len(category_list), 5)]
        print("\n")
        print(tb(tabular_list, tablefmt='rounded_grid'))

        category_nums = input("Choose 1 or more categories (e.g. 1 3 10 or 1,3,10): ")
        inputs = category_nums.replace(',', ' ').split()
        user_categories = []
        try:
            for val in inputs:
                num = int(val)
                if num in categories:
                    user_categories.append(categories[num])
                else:
                    raise ValueError(f"{num} is not valid category number")
        except ValueError as e:
            print("Invalid Input:", e)
            return get_questions()

        final_categories = ','.join(user_categories)
        print("\nYour selected categories: \n", final_categories.replace(',', '--').title())

        print("\n")
        print("-------------------------------")
        # print("1.Easy")
        # print("2.Medium")
        # print("3.Hard")
        print(tb([['1.', 'Easy'], ['2.', 'Medium'], ['3.', 'Hard']], tablefmt='rounded_grid'))
        try:
            difficulty = int(input("Choose difficulty: "))

            if difficulty not in [1, 2, 3]:
                raise ValueError

            num_of_questions = int(input("Number of questions you want to generate: "))
            match difficulty:
                case 1:
                    return filter_que_ans('easy', num_of_questions, final_categories)
                case 2:
                    return filter_que_ans('medium', num_of_questions, final_categories)
                case 3:
                    return filter_que_ans('hard', num_of_questions, final_categories)
        except ValueError:
            print("-----*------Invalid Input-----*------\n-----*------Choose option between 1 to 3-----*------")
            pass


def game(questions):
    score = 0
    for i in range(0, len(questions)):
        question = questions[i]
        print(tb([[i + 1, question['question']]], tablefmt='rounded_outline'))
        options = question['options']
        tbl = [[f'A.{options["A"]}', f'B.{options["B"]}'],
               [f'C.{options["C"]}', f'D.{options["D"]}']]
        print(tb(tbl, tablefmt='rounded_grid'))

        while True:
            try:
                user_answer = input("Select an option: ").upper()
                if user_answer in ['A', 'B', 'C', 'D']:
                    break
                else:
                    raise ValueError
            except ValueError:
                print("Choose from one of 'A', 'B', 'C', 'D'")
                pass

        if options[user_answer] == question['answer']:
            print('Correct answer!🫡\n')
            score += 1
        else:
            print('☠️  Incorrect answer!  ☠️')
            print('☑️  Correct answer:', question['answer'])
            print('\n')

    print(f"-----\nYour final score is {score}\n-------")
    return score

def leaderboard(user_name, score, filename='names.csv'):  # stores all over score to make leaderboard in csv
    data = []
    updated = False
    try:
        with open(filename, 'r', newline='') as file:
            reader = csv.DictReader(file)
            for row in reader:
                if row["Name"] == user_name:
                    row['score'] = str(int(row['score']) + score)
                    updated = True
                data.append(row)
    except FileNotFoundError:
        pass

    if not updated:
        data.append({'Name': user_name, 'score': str(score)})

    with open(filename, 'w', newline='') as file:
        writer = csv.DictWriter(file, fieldnames=['Name', 'score'])
        writer.writeheader()
        writer.writerows(data)


def show_leaderboard():
    try:
        print(tb([["Player", "Score"]], tablefmt='rounded_grid'))
        data = []
        with open('names.csv', 'r', newline='') as file:
            reader = csv.DictReader(file)
            for row in reader:
                data.append([row['Name'], row['score']])
            data.sort(key=lambda x: int(x[1]), reverse=True)

        print(tb(data, tablefmt='rounded_grid'))
    except FileNotFoundError:
        print("There is no one in leaderboard yet!!")

if __name__ == '__main__':
    main()
