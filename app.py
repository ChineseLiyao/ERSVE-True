from flask import Flask, render_template, session, request
from flask_session import Session

# app定义
app = Flask(__name__)
# 设置session
app.config['SESSION_TYPE'] = 'filesystem'
app.config['SECRET_KEY'] = 'super secret key'

# 设置session
Session(app)

# 定义主页路由
@app.route('/')
def index():
    if session.get('yijingyouzhanghu') == None:
        session['yijingyouzhanghu'] = "hh"
        return render_template('hy.html')
    else:
        return render_template('index.html')

# 定义任务列表路由
@app.route('/rw')
def Nmail():
    return render_template('rw.html')

# 定义国际医疗服务器路由
@app.route('/MED')
def MED():
    return render_template('MED.html')

# MED服务器管你员登录
@app.route('/MED/accept')
def sessionchaxun():
    return render_template('MEDA.html')

@app.route('/med/shouquan', methods=['POST'])
def accept():
        if request.form.get("password") == "MEDSqlPass":
            session["MED"] = "YES"
            return render_template("accept.html")
        elif request.form.get("password") == None:
            return render_template("MEDA.html")
        else:
            return render_template("PassNo.html")

# 医疗服务Sql数据库路由
@app.route('/MED/Sql')
def Sql():
    try:
     if session["MED"] == "YES":
        return render_template("Sql.html")
    except:
        return render_template("needadmin.html")

# 定义小明心脏起搏器路由
@app.route('/MED/PACE/10324')
def PACE():
    try:
        return render_template("PACE.html")
    except:
        return render_template("needadmin.html")

# 定义Pace产品服务器路由
@app.route('/XPACE')
def XPACE():
    return render_template('XPACE.html')

# PACE管你员二
@app.route('/MED/PACE/accept')
def PACEPACE():
    return render_template('PACEA.html')

@app.route('/pace/shouquan', methods=['GET'])
def acccccept():
        if request.form.get("password") == "EpASSwORD":
            session["PACE"] = "YES"
            return render_template("accept.html")
        elif request.form.get("password") == None:
            return render_template("PACEA.html")
        else:
            return render_template("PassNo.html")

# MEDSqlAAA
@app.route('/medsqlaaa')
def medsqlaaa():
    return render_template("medsqlaaa.html")

# EnTh构建服务器
@app.route('/EnTh')
def EnTh():
    return render_template("Enth.html")

# EnTh构建服务器
@app.route('/EnThService')
def EnThService():
    return render_template("EnThService.html")

@app.route('/EnTh/Kill')
def EnThKill():
    return render_template("EnThKill.html")

# 胜利
@app.route('/NPTP/NPTP/NPTP/NPTP')
def NPTP():
        return render_template("Win.html")
# 登录路由示例
# @app.route('/accept')
# def sessionchaxun():
#     return render_template('Login.html')

# @app.route('/shouquan', methods=['POST'])
# def accept():
#         if request.form.get("password") == "lrx123456":
#             session["XMGLY"] = "YES"
#             return render_template("ysq.html")
#         elif request.form.get("password") == None:
#             return render_template("Login.html")
#         else:
#             return render_template("Not.html")

if __name__ == '__main__':
    app.run(host='0.0.0.0',port=32323)

