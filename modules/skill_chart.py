import matplotlib.pyplot as plt


def create_category_chart(categories):


    names = []

    values = []


    for category, skills in categories.items():

        names.append(category)

        values.append(len(skills))


    fig, ax = plt.subplots(
        figsize=(8,5)
    )


    ax.bar(
        names,
        values
    )


    ax.set_title(
        "Resume Skill Distribution"
    )


    ax.set_ylabel(
        "Number of Skills"
    )


    plt.xticks(
        rotation=30,
        ha="right"
    )


    plt.tight_layout()


    return fig

