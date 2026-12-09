import sys

# Time string
t_in, t_out = input().split()

t_in_spl = t_in.split(':', 2)
t_in_hr = int(t_in_spl[0])
t_in_min = int(t_in_spl[1])

t_out_spl = t_out.split(':', 2)
t_out_hr = int(t_out_spl[0])
t_out_min = int(t_out_spl[1])


""" Input Guard / Fail Condition
นาทีไม่อยู่ในช่วง 0–59
เวลาเข้าหรือเวลาออกอยู่นอกช่วงเวลาบริการ 7:00–23:00 (23:00 ยังถือว่าอยู่ในช่วง)
เวลาออกมาก่อนเวลาเข้า
"""

T_START_SERVICE_SEC = 7 * 60 * 60
T_STOP_SERVICE_SEC = 23 * 60 * 60

if t_in_min not in range(60) or t_out_min not in range(60):
    print("Invalid")
    sys.exit()

t_in_total_sec = (t_in_hr * 60 * 60) + (t_in_min * 60)
t_out_total_sec = (t_out_hr * 60 * 60) + (t_out_min * 60)

if t_in_total_sec not in range(T_START_SERVICE_SEC, T_STOP_SERVICE_SEC + 1) or t_out_total_sec not in range(T_START_SERVICE_SEC, T_STOP_SERVICE_SEC + 1):
    print("Invalid")
    sys.exit()

if t_out_total_sec < t_in_total_sec:
    print("Invalid")
    sys.exit()

delta_time = t_out_total_sec - t_in_total_sec
print(delta_time)

delta_hr, delta_min_f = divmod(delta_time, 3600)
delta_min_f /= (60)
delta_min = int(delta_min_f)

"""
T ≤ 15 นาที	ไม่คิดค่าบริการ (0 บาท)
T > 15 นาที และ H ≤ 3	ชั่วโมงละ 10 บาท
4 ≤ H ≤ 6	3 ชั่วโมงแรก 30 บาท + ชั่วโมงที่ 4–6 ชั่วโมงละ 20 บาท
H > 6	เหมาจ่าย 200 บาท
"""

fare = 0

calc_hr = delta_hr
if delta_min > 0:
    calc_hr += 1

if calc_hr <= 3:
    fare += 10 * calc_hr
elif calc_hr in range(4, 7):
    fare += 30 + (calc_hr - 3) * 20
elif calc_hr > 6:
    fare += 200

print(f"Duration {delta_hr} hr {delta_min} min Fee: {fare} Baht")
