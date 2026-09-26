from image_generator import create_post_image


create_post_image(

    headline="Severe Weather Disrupts Flights Across Fauget City",

    summary=(
        "Severe weather conditions have caused "
        "flight disruptions across the region, "
        "affecting travelers and airport operations."
    ),

    category="world",

    source="Example News",

    image_url=(
        "https://images.unsplash.com/"
        "photo-1436491865332-7a61a109cc05"
        "?auto=format&fit=crop&w=1200&q=90"
    ),

    output_path="output/test_post.jpg"
)


print()
print("Image generated successfully!")