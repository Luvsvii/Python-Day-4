import FreeSimpleGUI as sg

layout = [
    [sg.Text('Harga:' )],
    [sg.Input(key='-HARGA-')],
    [sg.Text('Kuantitas:' )],
    [sg.Input(key='-QTY-')],
    [sg.Button('Hitung Total')],
    [sg.Text('Total: Rp.0.00', key='-TOTAL-')]
]

window = sg.Window('Program Kasir', layout)

while True:
    event, values = window.read()
    if event == sg.WIN_CLOSED:
        break
    if event == 'Hitung Total':
        try:
            total = float(values['-HARGA-']) * float(values['-QTY-'])
            window['-TOTAL-'].update(f'Total: Rp.{total:.2f}')
        except:
            window['-TOTAL-'].update('Input salah')

window.close()
