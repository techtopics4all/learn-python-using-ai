# Challenge 7: small reusable functions
def is_leap_year(year):
    return (year % 4 == 0 and year % 100 != 0) or year % 400 == 0


def count_passed(scores, pass_mark=60):
    count = 0
    for score in scores:
        if score >= pass_mark:
            count += 1
    return count


print(is_leap_year(2024), is_leap_year(1900))
print(count_passed([84, 92, 63, 75, 52]))
print(count_passed([84, 92, 63, 75, 52], pass_mark=80))
