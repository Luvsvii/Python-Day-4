import FreeSimpleGUI as sg

sg.theme('LightBlue')

layout = [
    [sg.Text('DATA SISWA BARU',
             justification='center',
             font=('Arial', 16, 'bold'),
             expand_x=True,
             background_color='#b2ebf2',
             pad=(0, 15))],

    [sg.Text('Nama Lengkap')],
    [sg.Input('Siswa Baru', key='nama')],

    [sg.Text('Tanggal Lahir')],
    [sg.Input('7 Juli 2007', key='tgl_lahir')],

    [sg.Text('Asal Sekolah')],
    [sg.Input('SMP', key='asal_sekolah')],

    [sg.Text('NISN')],
    [sg.Input('12345', key='nisn')],

    [sg.Text('Nama Ayah')],
    [sg.Input('Ayah', key='ayah')],

    [sg.Text('Nama Ibu')],
    [sg.Input('Ibu', key='ibu')],

    [sg.Text('Nomor Telepon / HP')],
    [sg.Input('987654321', key='telepon')],

    [sg.Text('Alamat')],
    [sg.Multiline('Rumah', size=(45, 4), key='alamat')],

    [sg.Push(),
     sg.Button('Hapus', button_color=('white', '#e57373')),
     sg.Button('Simpan', button_color=('white', '#81c784'))]
]

window = sg.Window(
    'MainWindow',
    layout,
    size=(500, 650),
    finalize=True
)

while True:
    event, values = window.read()

    if event == sg.WINDOW_CLOSED:
        break

    if event == 'Hapus':
        for key in values:
            window[key].update('')

    if event == 'Simpan':
        print("=== DATA SISWA BARU ===")
        print("Nama           :", values['nama'])
        print("Tanggal Lahir  :", values['tgl_lahir'])
        print("Asal Sekolah   :", values['asal_sekolah'])
        print("NISN           :", values['nisn'])
        print("Nama Ayah      :", values['ayah'])
        print("Nama Ibu       :", values['ibu'])
        print("Telepon        :", values['telepon'])
        print("Alamat         :", values['alamat'])

window.close()
