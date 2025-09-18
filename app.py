from flask import Flask, render_template

def create_app():
    app = Flask(__name__)

    # Landing page
    @app.route("/")
    def landing():
        return render_template("index.html")

    # Hospitals page
    @app.route("/hospitals")
    def hospitals():
        return render_template("hospitals.html")

    # Admin Dashboard
    @app.route("/admin")
    def admin():
        return render_template("admin.html")

    return app


if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)
