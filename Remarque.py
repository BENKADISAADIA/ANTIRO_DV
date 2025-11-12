def remarque(note: int) -> str:
    if note == 18:
        return "ممتاز"
    if note== 16 or note == 17 :
        return "ممتاز"
    if note == 14 or note == 15:
       return "جيد جيدا"
    if note==12 or note==13:
        return "جيد"
    if note <10 :
      return "غير ناجح"
    return "مقبول"
