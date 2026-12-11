def handle_calc(req):
    print(eval(req.args['formula']))
    return 'ok'
