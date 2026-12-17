from flask import Flask, render_template, url_for, request, redirect

app = Flask(__name__)


@app.route('/')
def my_portfolio():
    return render_template('index.html')


@app.route('/<string:page_name>')
def html_page(page_name):
    return render_template(page_name)


@app.route('/submit_form', methods=['POST', 'GET'])
def submit_form():
    if request.method == 'POST':
        data = request.form.to_dict()
        print(data)
        with open('database.txt', mode='a', encoding='utf-8') as database:
            database.write(f"{data}\n")
        return redirect('/thankyou.html')
    else:
        return 'Something went wrong. Try again!'


if __name__ == '__main__':
    app.run(debug=True)