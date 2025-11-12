def remarque(note: int) -> str:
    if note == 15:
        return "جيد جيدا"
    if note == 14:
       return "جيد جيدا"
    if note==12 or note==13:
        return "جيد"
    if note <10 :
      return "غير ناجح"
    return "مقبول"
