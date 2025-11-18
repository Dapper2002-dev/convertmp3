import io, os, zipfile, tempfile
from django.http import HttpResponse, HttpResponseBadRequest
from django.shortcuts import render
from pydub import AudioSegment
from pydub.utils import which

AudioSegment.converter = r"C:\ffmpeg-8.0-essentials_build\bin\ffmpeg.exe"
AudioSegment.ffprobe = r"C:\ffmpeg-8.0-essentials_build\bin\ffprobe.exe"


def convert_multiple_m4a_to_mp3(request):
    if request.method == 'POST':
        files = request.FILES.getlist('audio_files')

        if len(files) > 100:
            return HttpResponseBadRequest("Error: Máximo 100 archivos permitidos")

        zip_buffer = io.BytesIO()
        with zipfile.ZipFile(zip_buffer, 'w') as zip_file:
            for uploaded_file in files:
                if uploaded_file.name.endswith('.m4a'):
                    temp_dir = tempfile.gettempdir()
                    safe_name = os.path.basename(uploaded_file.name)
                    temp_path = os.path.join(temp_dir, safe_name)

                    # Guardar archivo temporal
                    with open(temp_path, 'wb') as f:
                        for chunk in uploaded_file.chunks():
                            f.write(chunk)

                    # Convertir a MP3
                    audio = AudioSegment.from_file(temp_path, format="m4a")
                    mp3_filename = uploaded_file.name.replace(".m4a", ".mp3")

                    mp3_io = io.BytesIO()
                    audio.export(mp3_io, format="mp3")

                    zip_file.writestr(mp3_filename, mp3_io.getvalue())

                    os.remove(temp_path)

        zip_buffer.seek(0)
        response = HttpResponse(zip_buffer, content_type='application/zip')
        response['Content-Disposition'] = 'attachment; filename="convertidos_mp3.zip"'
        return response

    # 👇 cuando sea GET muestra tu formulario arrastrar/soltar
    return render(request, "converter/index.html")