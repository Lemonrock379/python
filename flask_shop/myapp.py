from flask import Flask, render_template
myapp = Flask(__name__)

@myapp.route('/')
def index():
    return render_template('index.html')

products = [
    {
        'id': 1,
        'name': 'Wireless Headphones',
        'description': 'หูฟังไร้สายคุณภาพสูงที่มาพร้อมกับเสียงที่คมชัดและเบสที่ลึก เหมาะสำหรับการฟังเพลงและการสนทนา',
        'price': 2500,
        'image': 'headphone.png',
        'stock': 10,
        'category': 'Accessories',
        'details': ''
    },
    {
        'id': 2,
        'name': 'Laptop',
        'description': 'แล็ปท็อปประสิทธิภาพสูงเหมาะสำหรับการทำงานและเกม',
        'price': 30000,
        'image': 'laptop.png',
        'stock': 5,
        'category': 'computers',
        'details': 'สำหรับเล่นเกมและการทำงานที่ต้องการประสิทธิภาพสูง'
    },
    {
        'id': 3,
        'name': 'Smartphone',
        'description': 'สมาร์ทโฟนสมัยใหม่พร้อมฟีเจอร์ล้ำสมัย',
        'price': 20000,
        'image': 'smartphone.png',
        'stock': 15,
        'category': 'mobile',
        'details': 'สมาร์ทโฟนที่มาพร้อมกับกล้องคุณภาพสูงและประสิทธิภาพการทำงานที่รวดเร็ว'
    },
    {
        'id': 4,
        'name': 'smartwatch',
        'description': 'สมาร์ทวอทช์สมัยใหม่พร้อมฟีเจอร์ล้ำสมัย',
        'price': 1500,
        'image': 'smartwatch.png',
        'stock': 18,
        'category': 'Accessories',
        'details': 'สมาร์ทวอทช์ที่มาพร้อมกับฟีเจอร์สุขภาพและการติดตามกิจกรรม'
    },]

if __name__ == '__main__':

    myapp.run(debug=True,port=5010,host='0.0.0.0')