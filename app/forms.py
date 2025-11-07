from flask import request

def get_form_fields(*names, cast=None):
    data = {}
    for n in names:
        data[n] = request.form.get(n, "").strip()
    if cast:
        for k, fn in cast.items():
            if k in data and data[k] != "":
                try:
                    data[k] = fn(data[k])
                except:
                    pass
    return data
