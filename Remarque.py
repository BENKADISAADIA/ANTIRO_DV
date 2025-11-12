def remarque(note: int) -> str:

    if note==12 or note==13:
        return "جيد"
    if note <10 :
      return "غير ناجح"
    return "مقبول"
