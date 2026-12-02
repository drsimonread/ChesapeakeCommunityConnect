from mapViewer.models import MapTag

new_tags = [
    "Biodiversity & Conservation",
    "Community Development & Placemaking",
    "Economic Diversity & Local Innovation",
    "Cultural Heritage & Expression",
    "Sustainable Food Systems",
    "Community Education & Workshops",
    "Youth-Led Initiatives",
    "Social Action & Impact",
    "Racial Healing"
]

tag_colors = {
    "Biodiversity & Conservation": "#4CAF50",
    "Community Development & Placemaking": "#2196F3",
    "Economic Diversity & Local Innovation": "#FF9800",
    "Cultural Heritage & Expression": "#D900FF",
    "Sustainable Food Systems": "#FFEB3B",
    "Community Education & Workshops": "#9500FF",
    "Youth-Led Initiatives": "#001AFF",
    "Social Action & Impact": "#FF1100",
    "Racial Healing": "#8585E2"
}

for name in new_tags:
    MapTag.objects.get_or_create(
        name=name,
        color=tag_colors.get(name, "#000000")
    )

print("MapTag table updated.")