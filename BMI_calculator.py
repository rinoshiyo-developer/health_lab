import streamlit as st

st.set_page_config(
    page_title='BMI Calculator',
    page_icon='⚕️',
    layout='centered'
)

st.title('⚕️ BMI Calculator')

st.write(
    '身長と体重を入力してBMIを計算します。'
)

height = st.number_input(
    '身長(cm)',
    min_value=100,
    max_value=250,
    value=170
)

weight = st.number_input(
    '体重(kg)',
    min_value=20,
    max_value=300,
    value=65
)

if st.button('BMIを計算'):

    # TODO
    # BMI計算ロジックを書く
    height_meter = height / 100
    bmi = weight / (height_meter * height_meter)

    st.subheader('計算結果')

    st.metric(
        label='BMI',
        value=f'{bmi:.1f}'
    )

    # TODO
    # 判定ロジックを書く

    if bmi < 18.5:  # 18.5未満：低体重（やせ）
        st.warning('痩せ気味です')
    elif bmi < 25:
        st.success('標準体重です')
    elif bmi < 30:
        st.warning('肥満（1度）です')
    elif bmi < 40:
        st.warning('肥満（2度）です')
    else:
        st.error('肥満（3度以上）です')
