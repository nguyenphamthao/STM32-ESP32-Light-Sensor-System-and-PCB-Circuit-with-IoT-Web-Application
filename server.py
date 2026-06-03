from flask import Flask, request, jsonify, render_template

app = Flask(__name__)

# Cập nhật thêm 2 biến cường độ ánh sáng
latest_sensor_data = {
    "indoor_light": "--",
    "outdoor_light": "--",
    "indoor_intensity": "--",
    "outdoor_intensity": "--",
    "motion": "--",
    "status": "Đang chờ kết nối..."
}

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/api/data', methods=['GET', 'POST'])
def handle_data():
    global latest_sensor_data
    
    if request.method == 'POST':
        try:
            incoming_data = request.get_json()
            if incoming_data:
                latest_sensor_data.update(incoming_data)
                return jsonify({"message": "Đã nhận dữ liệu thành công"}), 200
            else:
                return jsonify({"error": "Không có dữ liệu JSON"}), 400
        except Exception as e:
            return jsonify({"error": str(e)}), 500

    elif request.method == 'GET':
        return jsonify(latest_sensor_data), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)