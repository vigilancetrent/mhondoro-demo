from .mhondoro import MhondoroTokenizer, Mhondoro, MhondoroPredictor

model_dict = {
    'mhondoro_tokenizer': MhondoroTokenizer,
    'mhondoro': Mhondoro,
    'mhondoro_predictor': MhondoroPredictor
}


def get_model_class(model_name):
    if model_name in model_dict:
        return model_dict[model_name]
    else:
        print(f"Model {model_name} not found in model_dict")
        raise NotImplementedError


