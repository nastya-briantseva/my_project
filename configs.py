TOC='6071972510:AAGvVLoVorrlJ6VJJkgXJWj4X92ISqM9WoI'
stiker1 = 'CAACAgIAAxkBAAIujGRBZ9OJTNXwWWj9IlI6uaOIiMGoAAJoBQACP5XMCiRXSxpZbLm1LwQ'
stiker2 = 'CAACAgIAAxkBAAIuimRBZ9Ca7D0nLsCh50vSbm_Uil7zAAJ3BQACP5XMCmWM0yxKQdlOLwQ'
days_subj={
        "Понедельник_чет":[["Русский язык", 'day_ch_pn_rya'], ["Информатика_проф", "day_ch_pn_inf"], ["Биология_проф", "day_ch_pn_bio"], ["Астрономия", "day_ch_pn_ast"]],
        "Вторник_чет":[["Математика", "day_ch_vt_mat"], ["Физика_проф", "day_ch_vt_fis_prof"],["Физика_база", "day_ch_vt_fis_bs"], ["Химия_проф", "day_ch_vt_him_prof"], ["Химия_база", "day_ch_vt_him_bs"]],
        "Среда_чет":[["Литература", "day_ch_cred_lit"], ["История", "day_ch_cred_ist"], ["Информатика_база", "day_ch_cred_inf"]],
        "Четверг_чет":[["Математика", "day_ch_cht_mat"], ["Физика_проф", "day_ch_cht_fis_prof"], ["Информатика_проф", "day_cht_ch_inf"], ["Химия_проф", "day_ch_cht_him_prof"], ["Биология_проф", "day_ch_cht_bio_prof"]],
        "Пятница_чет":[["Математика", "day_ch_pat_mat"], ["Электив", "day_ch_pat_el"], ["Физика_проф", "day_ch_pat_fis_prof"], ["Химия_проф", "day_ch_pat_him_prof"]],
        "Суббота_чет":[["Биология_база", "day_ch_sub_bio"], ["Литература", "day_ch_sub_lit"], ["Английский язык_МА", "day_ch_sub_eng_ma"], ["Английский язык_ЛВ", "day_ch_sub_eng_lv"]],
        "Понедельник_нечет":[["Русский язык", "day_pn_rya"], ["Информатика_проф", "day_pn_inf"], ["Биология_проф", "day_pn_bio"]],
        "Вторник_нечет":[["Математика", "day_vt_mat"], ["Физика_проф", "day_vt_fis_prof"], ["Физика_база", "day_vt_fis_bs"], ["Химия_проф", "day_vt_him_prof"], ["Химия_база", "day_vt_him_bs"]],
        "Среда_нечет":[["История", "day_cred_ist"], ["Информатика_проф", "day_cred_inf"], ["Математика", "day_cred_mat"], ["Химия_проф", "day_cred_him"]],
        "Четверг_нечет":[["Математика", "day_ch_mat"], ["Физика_проф", "day_ch_fis_prof"], ["Английский язык_МА", "day_ch_eng_ma"], ["Английский язык_ЛВ", "day_ch_eng_lv"], ["Биология_проф", "day_ch_bio_prof"]],
        "Пятница_нечет":[["Математика", "day_pat_mat"], ["Электив", "day_pat_el"], ["Английский язык_МА", "day_pat_eng_ma"], ["Английский язык_ЛВ", "day_pat_eng_lv"]],
        "Суббота_нечет":[["Биология_база", "day_sub_bio"], ["Литература", "day_sub_lit"], ["Информатика_база", "day_sub_inf"]] 
    }
days_callback={
    "Понедельник_чет":"day_pon_chet", "Вторник_чет":"day_vt_chet", "Среда_чет":"day_cred_chet", "Четверг_чет":"day_ch_chet", "Пятница_чет":"day_pat_chet", "Суббота_чет":"day_sub_chet",
    "Понедельник_нечет":"day_pon_odd", "Вторник_нечет":"day_vt_odd", "Среда_нечет":"day_cred_odd", "Четверг_нечет":"day_ch_odd", "Пятница_нечет":"day_pat_odd", "Суббота_нечет":"day_sub_odd"
}