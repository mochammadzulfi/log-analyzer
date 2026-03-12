import matplotlib.pyplot as plt

def show_chart(levels):

    labels = list(levels.keys())
    values = list(levels.values())

    plt.bar(labels, values)

    plt.title("Log Level Distribution")
    plt.xlabel("Log Level")
    plt.ylabel("Count")

    plt.show()