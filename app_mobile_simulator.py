import streamlit as st
import numpy as np
import pandas as pd
import time

# Настройка страницы под мобильный интерфейс (узкий макет)
st.set_page_config(
    page_title="Garant-Fleet Mobile Control",
    page_icon="📱",
    layout="centered"
)

# Стилизация под экран смартфона и корпоративные цвета платформы
st.markdown("""
    <style>
    .reportview-container .main .block-container { max-width: 400px; padding: 10px; }
    .stButton>button { width: 100%; background-color: #1a365d; color: white; border-radius: 8px; }
    .stButton>button:hover { background-color: #2b6cb0; color: white; }
    .main-title { font-size: 20px; font-weight: bold; color: #1a365d; text-align: center; margin-bottom: 2px; }
    .subtitle { font-size: 11px; color: #718096; text-align: center; margin-bottom: 20px; text-transform: uppercase; letter-spacing: 1px; }
    .status-box { padding: 12px; border-radius: 8px; border-left: 5px solid #1a365d; background-color: #f7fafc; margin-bottom: 15px; }
    </style>
""", unsafe_allow_html=True)

st.markdown('<div class="main-title">Garant-Fleet AI</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Mobile Driver Hub & MFA Layer</div>', unsafe_allow_html=True)

# Инициализация состояний сессии для интерактивности
if 'authenticated' not in st.session_state:
    st.session_state.authenticated = False
if 'fuel_mode' not in st.session_state:
    st.session_state.fuel_mode = "Normal"

# Боковое меню / Хедер устройства
st.sidebar.markdown("### Vehicle Telematics Node")
vehicle_id = st.sidebar.text_input("Vehicle UUID Reference", "GF-994X-TRUCK")
gateway_status = st.sidebar.success("Edge Node Connectivity: ONLINE")

# Создание вкладок-экранов смартфона
tab1, tab2, tab3 = st.tabs(["🔒 Auth (ID)", "👀 Safety (DSM)", "⛽ Fuel Monitoring"])

# ==========================================
# ЭКРАН 1: БИОМЕТРИЧЕСКАЯ АУТЕНТИФИКАЦИЯ (Garant-Fleet ID)
# ==========================================
with tab1:
    st.markdown("### Cyber-Physical Authentication")
    st.write("Используйте фронтальную камеру смартфона как второй фактор (MFA) при блокировке зажигания или отказе бортовых датчиков.")
    
    if not st.session_state.authenticated:
        st.warning("Vehicle State: ENGINE LOCKED (Pending Verification)")
        
        if st.button("Activate FaceID Scan"):
            with st.spinner("Executing Edge AI Pipeline (MTCNN mesh mapping)..."):
                time.sleep(1.5) # Симуляция задержки вычислений нейросети
            
            st.session_state.authenticated = True
            st.rerun()
    else:
        st.success("Vehicle State: ENGINE UNLOCKED")
        st.markdown("""
            <div class="status-box" style="border-left-color: #2f855a;">
                <strong>Identity Verification Payload:</strong><br>
                • Operator: Verified Match<br>
                • Passive Liveness Score: 99.64% (Passed)<br>
                • Anti-Spoofing Spectrum: NIR Compliant<br>
                • Token Descriptors: 128-D Vector Hashed & Transmitted via MQTT
            </div>
        """, unsafe_allow_html=True)
        
        if st.button("Lock Engine Ignition"):
            st.session_state.authenticated = False
            st.rerun()

# ==========================================
# ЭКРАН 2: МОНИТОРИНГ УСТАЛОСТИ (Garant-Fleet DSM)
# ==========================================
with tab2:
    st.markdown("### Driver Fatigue Diagnostics")
    st.write("Симуляция инференса математической модели EAR (Eye Aspect Ratio) через мобильный вычислительный узел.")
    
    # Интерактивный ползунок для имитации изменения состояния глаз
    ear_slider = st.slider("Симуляция числового значения EAR", min_value=0.10, max_value=0.40, value=0.35, step=0.01)
    
    st.metric(label="Current Eye Aspect Ratio (EAR)", value=f"{ear_slider:.2f}")
    
    if ear_slider >= 0.25:
        st.success("Driver State: ALERT & COGNITIVELY ACTIVE")
    elif 0.18 <= ear_slider < 0.25:
        st.warning("Driver State: DROWSINESS WARNING (Blink Duration Escalation)")
        st.code("[WARN] EAR metric below optimize threshold. Local haptic alert sent.")
    else:
        st.markdown("<h4 style='color: #c53030; animation: blinker 1s linear infinite;'>🚨 CRITICAL: MICRO-SLEEP DETECTED!</h4>", unsafe_allow_html=True)
        st.error("AUTOMATED MITIGATION ENGAGED: In-cabin alarm triggered. Broadcasting payload to Fleet Dispatch Hub via central platform.")

# ==========================================
# ЭКРАН 3: КОНТРОЛЬ ТОПЛИВА (Garant-Fleet Fuel)
# ==========================================
with tab3:
    st.markdown("### Anti-Fraud Fuel Telematics")
    st.write("График емкостного датчика уровня топлива (LLS) с фильтрацией шумов в реальном времени.")
    
    mode = st.radio("Режим работы транспортного средства:", ["Нормальный рейс (Сглаживание волн)", "Симуляция кражи (Микро-слив)"])
    
    # Генерация синтетических данных телематики
    np.random.seed(42)
    time_steps = np.arange(1, 51)
    
    if mode == "Нормальный рейс (Сглаживание волн)":
        # Колебания топлива из-за движения (sloshing)
        raw_signal = 400 - (time_steps * 0.2) + np.random.normal(0, 8, size=50)
        # Алгоритм скользящего среднего (Moving Window Filter)
        filtered_signal = pd.Series(raw_signal).rolling(window=5, min_periods=1).mean()
    else:
        # Резкое падение уровня топлива на стоянке (слив)
        raw_signal = 400 - (time_steps * 0.2) + np.random.normal(0, 1, size=50)
        raw_signal[25:] = raw_signal[25:] - (np.arange(0, 25) * 3.5) # Имитация кражи
        filtered_signal = pd.Series(raw_signal).rolling(window=3, min_periods=1).mean()
        
        if not st.session_state.authenticated:
            st.error("🚨 ALARM: Fuel drop detected while ignition key parameter is NULL! Theft in progress.")
        else:
            st.warning("[NOTICE] High volumetric fuel consumption recorded. Verifying engine consumption load mapping.")

    # Вывод интерактивного графика для адвоката/USCIS
    chart_data = pd.DataFrame({
        "Raw Telemetry (Sensor Output)": raw_signal,
        "Filtered Telemetry (Garant-Fleet Filter)": filtered_signal
    })
    st.line_chart(chart_data)
    st.caption("Математическое сглаживание шумов датчика (CAN J1939 / RS485 Modbus) фильтрами движущегося окна.")
