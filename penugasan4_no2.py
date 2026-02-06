import FreeSimpleGUI as sg

TARIF = 2000

layout = [
    [sg.Text('No Plat Polisi'), sg.Input(key='-PLAT-')],
    [sg.Text('Waktu Masuk (jam)'), sg.Input(key='-MASUK-')],
    [sg.Text('Waktu Keluar (jam)'), sg.Input(key='-KELUAR-')],
    [sg.Button('Hitung Biaya')],
    [sg.Text('Biaya: Rp.0', key='-BIAYA-')]
]

window = sg.Window('Program Parkir', layout)

while True:
    event, values = window.read()
    if event == sg.WIN_CLOSED:
        break
    if event == 'Hitung Biaya':
        try:
            jam = int(values['-KELUAR-']) - int(values['-MASUK-'])
            biaya = jam * TARIF
            window['-BIAYA-'].update(f'Biaya: Rp.{biaya}')
        except:
            window['-BIAYA-'].update('Input salah')

window.close()
