from flask import Flask, render_template,request,redirect,url_for
# Flask(__name__) parameter is like main function in C like code will start execute first this function
app=Flask(__name__) # this is the WSGI (web server gateway interface) which is like protocol to communicate with jinja2
# jinja2 is the webserver which will help to create webpages by taking requests from WSGI

@app.route("/")
def welcome():
    return "welcom to the page runn again, changes after adding argument debug=true for app.run"
# using route we can also add pages like index, after running applicaton in the webpage if you type /index it will route to index page
#to route to a particular page from the project folder use import render_template package
# then it will navigate to project template folder and check for the specific index.html page
# if the page not available in templates folder then it will throw 404 page error
@app.route("/index")
def indexpage():
    #return f"This is index page"
    return render_template('index.html')
# this will check in flaskBasics/templates/ folder for About.html using render_template package
@app.route("/About")
def Aboutpage():
    return render_template('About.html')
# this will exeute on form level
@app.route('/form',methods=['GET','POST'])
def form():
    if request.method=='POST':
        name=request.form['name']
        return f'the form name is {name}'
    return render_template('/form.html')
# this will execute on method name of html page that is submit button
@app.route('/submit',methods=['POST'])
def submit():
    if request.method=='POST':
        name=request.form['name']
        return f"now it hit the submit button {name}"
    return render_template('/form.html')
# jinja 2 Template to pass variable value to another page
'''
{{<variable name>}} is the syntax to pass variable from one page to another page
{%....%} is syntax for keepint if conditions, For loops
{#...#} is syntax for passing comment section
'''
@app.route('/namegiven/<name>') # to pass argument as type int or flot or boolean need to give <int:score>
# where int is type and score is variable by defualt it is string variable
def namegiven(name):
    res=''
    if name == 'Raghu':
        res = 'Success Raghu'
    else :
        res = 'Success' 
# in browser you need to pass argument value name as http://127.0.0.1:5000/namegiven/Raghu
    return render_template('results.html',passedval=res)     

# to pass integer value and pass dictionary value
@app.route('/scorepage/<int:score>')
def scorepage(score):
    stdname='Raghuram'
    res1=''
    if score>=50:
        res1 = "PASS"
    else:
        res1 = 'FAIL'
    exp={"name":"Rahuram",'scored':score,'result':res1}
    return render_template('result1.html',expvalues=exp)    
# below will check if condition in the html file results2.html
@app.route('/result2/<int:score>')
def chkif(score):
    exp={"name":"Rahuram",'scored':score,}
    return render_template('results2.html',expvals=exp)

@app.route('/dataform')
def dataform():

    return render_template('Dataread.html')



@app.route('/submitdata',methods=['POST','GET'])
def submitdata():
    totalscore=0
    if request.method == 'POST':
       maths=int(request.form['MATHS'])
       physics=int(request.form['physics'])
       chemistry=int(request.form['chemistry'])
       totalscore=(maths+physics+chemistry) / 3
    return redirect(url_for('chkif',score=totalscore))   




if __name__ == "__main__":
    # below will not restart the server means if any changes need to restart the server again to reflect changes
    #app.run() # this will run the app application
# below will restart the server automatically if any changes in the application need to pass parameter "app.run(debug=True)"
    app.run(debug=True)
