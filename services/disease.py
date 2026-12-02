import os
def predict_disease(image_path):
    model_path="models/crop_disease_model.keras"
    if not os.path.exists(model_path):
        return {"label":"No trained model installed","confidence":None,
        "message":"Image uploaded. No diagnosis has been made because a trained model is not installed. Confirm symptoms with an agricultural expert."}
    try:
        import numpy as np
        from PIL import Image
        from tensorflow.keras.models import load_model
        model=load_model(model_path)
        with open("models/class_names.txt",encoding="utf-8") as f:
            names=[x.strip() for x in f if x.strip()]
        img=Image.open(image_path).convert("RGB").resize((224,224))
        arr=np.asarray(img,dtype="float32")/255.0
        probs=model.predict(np.expand_dims(arr,0),verbose=0)[0]
        idx=int(np.argmax(probs))
        if idx>=len(names): raise ValueError("class_names.txt does not match model output")
        return {"label":names[idx],"confidence":round(float(probs[idx])*100,2),
        "message":"Automated screening only, not a confirmed diagnosis. Verify before taking action."}
    except Exception as exc:
        return {"label":"Prediction unavailable","confidence":None,"message":str(exc)}
