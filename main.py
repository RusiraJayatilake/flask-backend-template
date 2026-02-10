from app import create_app

# Flask app runner -> Entry point to the template
app = create_app()

if __name__ == "__main__":
    app.run(debug=True)
