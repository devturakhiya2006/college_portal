from django.http import HttpResponse

def home(request):
    content = '''
    <style>
        body { font-family: 'Arial', sans-serif; background-color: #f4f4f9; padding: 50px; }
        .card { background: white; padding: 20px; border-radius: 10px; box-shadow: 0 4px 8px rgba(0,0,0,0.1); max-width: 400px; margin: auto; text-align: center; }
        h1 { color: #333; }
        p { font-size: 18px; color: #666; }
    </style>
    <div class="card">
        <h1>Hello, welcome to Django</h1>
        <p><strong>Name:</strong> Prajapati Dev Sanjaybhai</p>
        <p><strong>Course:</strong> IMsc(it) - Div:B</p>
        <p><strong>Roll No:</strong> 2145</p>
    </div>
    '''
    return HttpResponse(content)