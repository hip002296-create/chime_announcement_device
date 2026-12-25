# PythonとHTML・CSSによるWebアプリ開発の基礎

## 改版履歴

| 版数 | 改版日 | 改版内容 | 作成者 |
|---|---|---|---|
| 1.0 | 2026/12/25 | 初版作成 | 谷口 |

## 1. はじめに

### 1.1 本資料の目的

本資料では、Pythonを使用したWebアプリケーション開発の基礎知識を学習する。

Webアプリケーションは、画面を表示するための技術や、内部で処理を行うための技術など、複数の技術を組み合わせて構成されている。

Pythonを使用してWebアプリケーションを開発する場合でも、Pythonだけですべての処理を実現するわけではない。

例えば、Webブラウザに表示する画面にはHTMLやCSSを使用し、画面上の操作に応じた動作にはJavaScriptを使用する場合がある。

本資料では、それぞれの技術の役割と関係性を理解し、Webアプリケーションがどのような仕組みで動作するのかを学習する。

### 1.2 学習する内容

本資料では、以下の内容を学習する。

1. Webアプリケーションの基本
2. Webアプリケーションの構成
3. Pythonの役割
4. HTMLの役割
5. CSSの役割
6. JavaScriptの役割
7. Flaskの基本
8. PythonとHTML・CSSの連携
9. Webアプリケーションの処理の流れ
10. 各技術を組み合わせた簡単なWebアプリケーションの例
11. 学習内容のまとめ

### 1.3 本資料の位置づけ

本資料は、Webアプリケーション開発に必要な基礎知識を身につけるための学習資料である。

特定の装置やアプリケーションの仕様を定義するものではなく、PythonやWeb関連技術の一般的な仕組みを理解することを目的とする。

---

## 2. Webアプリケーションの基本

### 2.1 Webアプリケーションとは

Webアプリケーションとは、Webブラウザを通じて利用するアプリケーションのことである。

一般的なWebサイトと同じように、ブラウザからURLにアクセスして画面を表示し、入力やボタン操作などを行うことができる。

例えば、以下のようなものがWebアプリケーションに該当する。

- ネットショッピングサイト
- オンライン予約システム
- 社内管理システム
- 勤怠管理システム
- ネットバンキング
- 機器の設定や状態を管理するWeb画面

Webアプリケーションは、利用者のパソコンに専用ソフトウェアをインストールしなくても、対応するWebブラウザがあれば利用できる場合が多い。

### 2.2 デスクトップアプリケーションとの違い

アプリケーションには、Webアプリケーション以外にもデスクトップアプリケーションがある。

デスクトップアプリケーションとは、パソコンなどにインストールして使用する一般的なソフトウェアのことである。

| 比較項目 | Webアプリケーション | デスクトップアプリケーション |
|---|---|---|
| 利用方法 | Webブラウザから利用 | 専用ソフトウェアを起動 |
| インストール | ブラウザ以外は不要な場合が多い | 通常はインストールが必要 |
| 画面表示 | HTMLなどを使用することが多い | GUIライブラリなどを使用する |
| 処理場所 | サーバー側とブラウザ側 | 利用者のパソコン側が中心 |
| 更新 | サーバー側の更新で利用者に反映できる場合が多い | 利用者側の更新が必要な場合がある |

ただし、Webアプリケーションでも、ブラウザ側で動作する処理とサーバー側で動作する処理がある。

また、Webアプリケーションが必ずインターネットを必要とするわけではない。

同じネットワーク内にある機器にWebサーバーを用意すれば、社内LANなどの閉じたネットワークでも利用できる。

### 2.3 WebブラウザとWebサーバー

Webアプリケーションを理解するうえで、WebブラウザとWebサーバーの役割を理解する必要がある。

**Webブラウザ**

利用者がWebページを表示したり操作したりするためのソフトウェアである。

代表例：

- Google Chrome
- Microsoft Edge
- Mozilla Firefox
- Safari

HTMLを読み込んで画面を表示し、CSSを適用して見た目を整え、JavaScriptを実行する。

**Webサーバー**

Webブラウザからの要求を受け取り、必要な処理を行って結果を返す仕組みである。

Webサーバーは、必ずしも大規模な専用サーバーである必要はない。

例えば、Raspberry Piや一般的なパソコンでも、Webサーバーとして動作させることができる。

---

## 3. Webアプリケーションの構成

### 3.1 基本的な構成

一般的なWebアプリケーションは、次のような役割に分けて考えることができる。

| 構成要素 | 主な役割 |
|---|---|
| フロントエンド | 利用者が直接操作する画面やブラウザ側の処理 |
| バックエンド | データの処理や保存など、サーバー側の処理 |
| データ保存領域 | 設定情報や利用者のデータなどを保存する場所 |

**フロントエンド**

利用者が目にする画面や、画面上で行う操作を担当する部分である。

主にHTML、CSS、JavaScriptなどが使用される。

**バックエンド**

画面から送られた情報を受け取り、必要な処理を行う部分である。

Pythonなどのプログラミング言語が使用される。

**データ保存領域**

アプリケーションが使用する情報を保存する場所である。

保存する情報に応じて、ファイルやデータベースなどが使用される。

### 3.2 フロントエンドとバックエンドの関係

例えば、Web画面から利用者が名前を入力して送信する場合、次のような流れになる。

1. 利用者がWebブラウザで画面を開く。
2. HTMLによって画面が表示される。
3. 利用者が名前を入力する。
4. 送信ボタンを押す。
5. 入力内容がWebサーバーに送信される。
6. サーバー側のPythonプログラムが入力内容を受け取る。
7. Pythonが必要な処理を行う。
8. 処理結果をWebブラウザに返す。
9. ブラウザに結果が表示される。

このように、フロントエンドとバックエンドが連携することでWebアプリケーションが動作する。

---

## 4. Pythonの役割

### 4.1 Pythonとは

Pythonは、さまざまな用途で使用されるプログラミング言語である。

文法が比較的読みやすく、Webアプリケーション開発、データ分析、機械学習、自動化など幅広い分野で利用されている。

Webアプリケーション開発では、主にサーバー側の処理を担当する。

### 4.2 WebアプリケーションにおけるPythonの役割

Pythonでは、例えば以下のような処理を実装できる。

- 利用者から送信された情報の受け取り
- ログイン認証
- 入力内容の確認
- 設定ファイルの読み込みや保存
- データの追加・変更・削除
- 音声ファイルの再生処理
- 予約情報に基づく処理
- 処理結果のWebブラウザへの返却

Pythonは、アプリケーションの中心となる処理を担当することが多い。

### 4.3 Pythonの簡単な例

```python
def add_numbers(a, b):
    return a + b

result = add_numbers(10, 20)

print(result)
```

このプログラムでは、2つの数値を受け取り、その合計を返している。

Webアプリケーションでも、このようなPythonの関数を利用して、入力された情報の計算や判定などを行う。

### 4.4 PythonだけでWebアプリケーションを作れるのか

Pythonだけでも、Webサーバーを動作させたり、簡単なWeb画面を返したりすることは可能である。

ただし、画面の構造やデザインを扱う場合には、HTMLやCSSを使用するのが一般的である。

PythonはWebアプリケーションの処理を担当し、HTMLやCSSは画面の表示を担当するというように、役割を分けることで開発や修正がしやすくなる。

したがって、開発でPythonを使用するという条件があっても、HTMLやCSSを使用できないという意味ではない。

使用する言語や技術の範囲は、開発時の要件やルールに従って決定する。

---

## 5. HTMLの役割

### 5.1 HTMLとは

HTMLは、HyperText Markup Languageの略称である。

Webページの構造や内容を記述するためのマークアップ言語である。

HTMLを使用すると、Webページに以下のような要素を配置できる。

- 見出し
- 文章
- 画像
- リンク
- 入力欄
- ボタン
- 表
- リスト

HTMLは、画面に何を表示するかを定義する役割を持つ。

### 5.2 HTMLの基本構造

HTMLファイルは、基本的に以下のような構造で記述する。

```html
<!DOCTYPE html>
<html lang="ja">
<head>
    <meta charset="UTF-8">
    <title>サンプル画面</title>
</head>
<body>
    <h1>こんにちは</h1>
    <p>これはサンプル画面です。</p>
</body>
</html>
```

主な要素の意味は以下のとおりである。

| 要素 | 役割 |
|---|---|
| `<!DOCTYPE html>` | HTMLの文書形式を宣言する |
| `<html>` | HTML文書全体を囲む |
| `<head>` | ページの情報を記述する |
| `<meta>` | 文字コードなどの情報を指定する |
| `<title>` | ブラウザのタブなどに表示するタイトル |
| `<body>` | 実際に画面に表示する内容を記述する |
| `<h1>` | 見出しを表示する |
| `<p>` | 段落を表示する |

HTMLでは、`<` と `>` で囲まれたタグを使用して、文章や画面要素の意味を表現する。

### 5.3 入力欄やボタンの作成

HTMLでは、利用者が操作するための入力欄やボタンも作成できる。

```html
<form action="/submit" method="post">
    <label for="username">ユーザー名：</label>
    <input type="text" id="username" name="username">

    <button type="submit">送信</button>
</form>
```

この例では、利用者がユーザー名を入力して送信ボタンを押すと、入力内容がサーバーに送信される。

`form` は入力内容をまとめて送信するための要素である。

`action` は送信先のURL、`method` は送信方法を指定する。

この例では、`POST` という方法で `/submit` に送信している。

### 5.4 HTMLの役割のまとめ

HTMLは、Web画面の骨組みを作る技術である。

画面に何を表示するか、どのような入力欄やボタンを配置するかなどを定義する。

ただし、HTMLだけでは細かなデザインや複雑な操作を実現するには限界がある。

そのため、CSSやJavaScriptと組み合わせて使用する。

---

## 6. CSSの役割

### 6.1 CSSとは

CSSは、Cascading Style Sheetsの略称である。

HTMLで作成したWebページの見た目を整えるためのスタイルシート言語である。

HTMLが画面の構造を担当するのに対して、CSSは画面のデザインを担当する。

### 6.2 CSSで指定できる内容

CSSでは、以下のような見た目を指定できる。

- 文字の色
- 文字の大きさ
- 背景色
- 枠線
- 余白
- 要素の配置
- 表のデザイン
- ボタンのデザイン
- 画面サイズに応じた表示方法

### 6.3 CSSの基本例

HTML：

```html
<h1 class="title">チャイム管理画面</h1>
<p class="message">設定を確認してください。</p>
```

CSS：

```css
.title {
    color: blue;
    font-size: 24px;
}

.message {
    color: gray;
    font-size: 16px;
}
```

この例では、見出しの文字色を青色、文字サイズを24ピクセルに設定している。

また、メッセージの文字色を灰色、文字サイズを16ピクセルに設定している。

### 6.4 CSSの記述方法

CSSはHTMLファイル内に直接記述することもできるが、別のCSSファイルとして分けて管理する方法が一般的である。

別ファイルに分けることで、画面の構造とデザインを分離できる。

HTML側では、以下のようにCSSファイルを読み込む。

```html
<link rel="stylesheet" href="/static/style.css">
```

CSSの具体的な保存場所やファイル構成については、別の学習資料で詳しく扱う。

### 6.5 CSSの役割のまとめ

CSSは、Web画面の見た目を整える技術である。

HTMLとCSSを分けることで、画面の構造を大きく変更せずにデザインだけを修正できる。

---

## 7. JavaScriptの役割

### 7.1 JavaScriptとは

JavaScriptは、Webブラウザ上で動作するプログラミング言語である。

HTMLで画面の構造を作り、CSSで見た目を整えた後、JavaScriptを使用することで画面上の操作に応じた動きを追加できる。

### 7.2 JavaScriptでできること

JavaScriptでは、例えば以下のような処理を実装できる。

- ボタンを押したときの動作
- 入力内容の確認
- メッセージの表示
- 画面の一部だけを更新する
- 入力欄の表示・非表示
- サーバーとの非同期通信
- 表示内容の動的な変更

### 7.3 JavaScriptの基本例

HTML：

```html
<button onclick="showMessage()">押してください</button>

<p id="message"></p>
```

JavaScript：

```javascript
function showMessage() {
    document.getElementById("message").textContent =
        "ボタンが押されました。";
}
```

この例では、ボタンを押すとJavaScriptの関数が実行され、画面上の文章が変更される。

### 7.4 JavaScriptは必ず必要なのか

JavaScriptは、すべてのWebアプリケーションで必須というわけではない。

例えば、入力欄に情報を入力して送信し、サーバー側で処理した結果を新しいページとして表示するだけであれば、JavaScriptを使用せずに実現できる。

一方で、画面を操作したときに即座に表示を変更したり、ページ全体を再読み込みせずにデータを取得したりする場合には、JavaScriptが役立つ。

必要な機能に応じて使用するかどうかを判断する。

---

## 8. Flaskの基本

### 8.1 Flaskとは

Flaskは、PythonでWebアプリケーションを開発するためのWebフレームワークである。

フレームワークとは、アプリケーションを開発する際に必要となる基本的な仕組みや機能をまとめたものである。

Flaskを使用すると、PythonでWebサーバーの処理やURLごとの動作などを比較的簡単に実装できる。

### 8.2 Flaskを使用する理由

PythonだけでWebサーバーを一から作ることも可能だが、HTTP通信の処理やURLの振り分けなどを自分で実装する必要がある。

Flaskを使用すると、これらの基本的な仕組みを利用できるため、アプリケーション固有の処理に集中しやすくなる。

Flaskでは、例えば以下のような処理を実装できる。

- Webブラウザからのアクセスを受け付ける
- URLに応じて処理を振り分ける
- HTMLファイルをブラウザに返す
- フォームから送信された情報を受け取る
- Pythonで処理した結果を画面に表示する

### 8.3 Flaskの基本例

```python
from flask import Flask

app = Flask(__name__)

@app.route("/")
def index():
    return "Hello, Flask!"

if __name__ == "__main__":
    app.run(debug=True)
```

主な記述の意味は以下のとおりである。

| 記述 | 意味 |
|---|---|
| `from flask import Flask` | Flaskを使用するために読み込む |
| `app = Flask(__name__)` | Flaskアプリケーションを作成する |
| `@app.route("/")` | URLの `/` にアクセスしたときの処理を指定する |
| `def index():` | アクセス時に実行する関数を定義する |
| `return` | ブラウザに返す内容を指定する |
| `app.run()` | 開発用Webサーバーを起動する |

このプログラムを実行してブラウザからアクセスすると、`Hello, Flask!` と表示される。

なお、`debug=True` は開発時のデバッグ機能を有効にする設定であり、公開環境では適切な設定に変更する必要がある。

### 8.4 URLとルーティング

Flaskでは、URLごとに実行する処理を指定できる。

この仕組みをルーティングという。

例えば、以下のように記述できる。

```python
@app.route("/")
def index():
    return "トップページ"

@app.route("/settings")
def settings():
    return "設定画面"
```

この場合、以下のようにアクセス先によって実行される処理が変わる。

| URL | 実行される処理 |
|---|---|
| `/` | index関数 |
| `/settings` | settings関数 |

Webアプリケーションでは、画面や機能ごとにURLを分けて管理することが多い。

### 8.5 HTMLファイルを表示する

Flaskでは、Pythonの中にHTMLを直接記述するだけでなく、HTMLファイルを読み込んでブラウザに返すことができる。

その際によく使用されるのが `render_template()` である。

```python
from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")
```

この例では、Flaskが `index.html` を読み込み、ブラウザに返している。

HTMLを別ファイルに分けることで、Pythonの処理と画面の構造を分けて管理できる。

### 8.6 HTMLにPythonの処理結果を渡す

Flaskでは、Pythonで処理した結果をHTMLに渡すこともできる。

Python：

```python
from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def index():
    username = "管理者"
    return render_template("index.html", name=username)
```

HTML：

```html
<h1>こんにちは、{{ name }}さん</h1>
```

この例では、Python側の `username` の値がHTML側の `name` に渡される。

`{{ name }}` は、Flaskで利用されるテンプレートエンジンであるJinjaの記法である。

この仕組みを使用すると、利用者の名前や装置の状態など、Pythonで取得した情報をWeb画面に表示できる。

---

## 9. PythonとHTML・CSSの連携

### 9.1 それぞれの役割

ここまで説明した技術の役割を整理する。

| 技術 | 主な役割 | 動作する場所 |
|---|---|---|
| Python | データ処理、認証、設定保存など | サーバー側 |
| Flask | Web通信やURLごとの処理を管理 | サーバー側 |
| HTML | Web画面の構造や内容を定義 | ブラウザ側 |
| CSS | Web画面の見た目を整える | ブラウザ側 |
| JavaScript | 画面操作やブラウザ側の動作を実装 | ブラウザ側 |

PythonとFlaskはサーバー側、HTML・CSS・JavaScriptは主にブラウザ側で動作する。

ただし、FlaskがHTMLを生成したり、JavaScriptからサーバーへ通信したりするため、それぞれが独立しているわけではない。

### 9.2 技術同士の関係

Webアプリケーションでは、以下のような関係で各技術が連携する。

1. PythonとFlaskでWebサーバーを動作させる。
2. Webブラウザからサーバーにアクセスする。
3. Flaskがアクセス先に応じてPythonの処理を実行する。
4. PythonがHTMLを返す。
5. ブラウザがHTMLを読み込む。
6. HTMLに指定されたCSSやJavaScriptを読み込む。
7. ブラウザが画面を表示する。
8. 利用者が操作すると、必要に応じてサーバーへ情報が送信される。

このように、複数の技術が連携してWebアプリケーションが動作する。

### 9.3 HTMLのフォームからPythonへ情報を送信する

例えば、利用者がWeb画面からユーザー名を入力し、送信ボタンを押す場合を考える。

HTML：

```html
<form action="/greet" method="post">
    <label for="username">ユーザー名：</label>
    <input type="text" id="username" name="username">

    <button type="submit">送信</button>
</form>
```

Python：

```python
from flask import Flask, request

app = Flask(__name__)

@app.route("/greet", methods=["POST"])
def greet():
    username = request.form.get("username", "")
    return f"こんにちは、{username}さん"
```

この例では、以下のような処理が行われる。

1. 利用者が入力欄に名前を入力する。
2. 送信ボタンを押す。
3. HTMLのフォームによって入力内容が送信される。
4. Flaskが `/greet` へのアクセスを受け付ける。
5. Pythonの `greet()` が実行される。
6. `request.form.get()` で入力内容を取得する。
7. Pythonが処理結果をブラウザに返す。

このように、HTMLで入力画面を作り、Pythonで入力内容を処理することができる。

実際のアプリケーションでは、入力値の検証や不正な入力への対応、認証・認可なども必要になる。

### 9.4 GETとPOSTの違い

Webブラウザからサーバーに情報を送る際には、HTTPのリクエストメソッドが使用される。

代表的なものにGETとPOSTがある。

| 項目 | GET | POST |
|---|---|---|
| 主な用途 | 情報の取得 | 情報の送信・登録・変更など |
| データの送信 | 主にURLのクエリ文字列 | 主にリクエスト本文 |
| ブラウザの履歴 | URLに条件が残る場合がある | 通常、送信内容はURLに表示されない |
| 主な利用例 | 一覧画面の表示、検索 | ログイン、設定保存、データ登録 |

POSTを使用したからといって、通信内容が自動的に暗号化されるわけではない。

通信内容を保護するためにはHTTPSなどの仕組みが必要である。

また、GETとPOSTは単なる送信方法の違いではなく、HTTP上での意味や用途も異なる。

---

## 10. 各技術を組み合わせたWebアプリケーションの例

### 10.1 サンプルの概要

ここでは、Python・Flask・HTML・CSSを組み合わせた簡単なWebアプリケーションを考える。

このサンプルでは、Web画面から名前を入力すると、Pythonがその名前を受け取り、結果を画面に表示する。

使用する技術は以下のとおりである。

| 技術 | 使用目的 |
|---|---|
| Python | 入力された名前を処理する |
| Flask | Webサーバーとして動作する |
| HTML | 入力画面と結果画面を作成する |
| CSS | 画面の見た目を整える |
| JavaScript | 今回は使用しない |

JavaScriptを使用しなくても、簡単な入力と送信の仕組みを実現できることがポイントである。

### 10.2 Python側のプログラム

ファイル名：`app.py`

```python
from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/greet", methods=["POST"])
def greet():
    username = request.form.get("username", "")
    return render_template("result.html", name=username)

if __name__ == "__main__":
    app.run(debug=True)
```

このプログラムでは、以下の2つのURLを使用している。

| URL | 処理 |
|---|---|
| `/` | 入力画面を表示する |
| `/greet` | 入力された名前を受け取り、結果画面を表示する |

### 10.3 入力画面のHTML

ファイル名：`index.html`

```html
<!DOCTYPE html>
<html lang="ja">
<head>
    <meta charset="UTF-8">
    <title>名前入力画面</title>
    <link rel="stylesheet" href="/static/style.css">
</head>
<body>
    <h1>名前入力画面</h1>

    <form action="/greet" method="post">
        <label for="username">名前を入力してください。</label>
        <input type="text" id="username" name="username" required>

        <button type="submit">送信</button>
    </form>
</body>
</html>
```

このHTMLでは、名前の入力欄と送信ボタンを表示している。

`required` を指定することで、ブラウザ側で未入力のまま送信することを防ぐ。

ただし、ブラウザ側の入力チェックだけでは不十分であり、実際のアプリケーションではサーバー側でも入力内容を確認する必要がある。

### 10.4 結果画面のHTML

ファイル名：`result.html`

```html
<!DOCTYPE html>
<html lang="ja">
<head>
    <meta charset="UTF-8">
    <title>結果画面</title>
    <link rel="stylesheet" href="/static/style.css">
</head>
<body>
    <h1>結果画面</h1>

    <p>こんにちは、{{ name }}さん。</p>

    <a href="/">戻る</a>
</body>
</html>
```

このHTMLでは、Pythonから渡された名前を表示している。

`{{ name }}` はJinjaのテンプレート記法であり、Pythonから渡された値が画面に反映される。

FlaskのJinjaテンプレートでは、通常、HTMLへの出力時に自動エスケープが行われる。ただし、エスケープを無効にする記述などを使用する場合は、別途安全性を確認する必要がある。

### 10.5 CSS

ファイル名：`style.css`

```css
body {
    font-family: sans-serif;
    margin: 40px;
    background-color: #f5f5f5;
}

h1 {
    color: #333333;
}

input {
    padding: 8px;
    margin: 10px;
}

button {
    padding: 8px 16px;
    cursor: pointer;
}
```

このCSSでは、文字の種類や背景色、入力欄やボタンの余白などを指定している。

### 10.6 サンプルの処理の流れ

このWebアプリケーションの処理は、以下のようになる。

1. Pythonのプログラムを実行する。
2. FlaskのWebサーバーが起動する。
3. Webブラウザから `/` にアクセスする。
4. Flaskが `index.html` を返す。
5. ブラウザがHTMLとCSSを読み込み、入力画面を表示する。
6. 利用者が名前を入力する。
7. 送信ボタンを押す。
8. 入力内容が `/greet` にPOST送信される。
9. FlaskがPythonの `greet()` を実行する。
10. Pythonが入力された名前を取得する。
11. Pythonが `result.html` に名前を渡す。
12. Flaskが結果画面を返す。
13. ブラウザに結果が表示される。

この例から、Pythonだけで画面のすべてを作るのではなく、HTMLやCSSと役割を分担してWebアプリケーションを構成できることが分かる。

---

## 11. 学習内容のまとめ

### 11.1 各技術の役割

今回学習した技術の役割を整理する。

| 技術 | 役割 |
|---|---|
| Python | アプリケーションの処理を実装する |
| Flask | PythonでWebアプリケーションを構築するためのフレームワーク |
| HTML | Web画面の構造や内容を定義する |
| CSS | Web画面のデザインを整える |
| JavaScript | ブラウザ上での動作や画面操作を実装する |

それぞれの技術には得意とする役割があり、組み合わせて使用することでWebアプリケーションを構築できる。

### 11.2 Pythonを使用する場合でもHTMLやCSSは必要なのか

Pythonを使用することが開発条件であっても、HTMLやCSSを使用することに問題はない。

Pythonは主にサーバー側の処理を担当し、HTMLやCSSはブラウザに表示する画面を担当するためである。

Webアプリケーションでは、それぞれの技術を適切に組み合わせて開発することが一般的である。

ただし、実際に使用できる言語やライブラリは、開発要件やプロジェクトのルールに従う必要がある。

### 11.3 JavaScriptは必要なのか

JavaScriptは、画面上の動きを増やしたり、ブラウザ側で処理を行ったりする場合に役立つ。

ただし、すべてのWebアプリケーションで必須というわけではない。

必要な機能に応じて使用するかどうかを判断する。

### 11.4 Webアプリケーション開発で重要なこと

Webアプリケーションを開発する際には、各技術の文法を覚えるだけでなく、どの技術がどの処理を担当しているのかを理解することが重要である。

例えば、画面の文字色を変更したい場合はCSS、画面に入力欄を追加したい場合はHTML、入力された値を保存したい場合はPython側の処理を確認する。

このように、変更したい内容と担当する技術を結びつけて考えることで、プログラムの構造を理解しやすくなる。

---

## 12. 参考情報

本資料の学習内容をさらに深めたい場合は、以下の公式ドキュメントを参考にする。

- Python公式ドキュメント  
  https://docs.python.org/ja/3/

- Flask公式ドキュメント  
  https://flask.palletsprojects.com/

- MDN Web Docs（HTML）  
  https://developer.mozilla.org/ja/docs/Web/HTML

- MDN Web Docs（CSS）  
  https://developer.mozilla.org/ja/docs/Web/CSS

- MDN Web Docs（JavaScript）  
  https://developer.mozilla.org/ja/docs/Web/JavaScript

- MDN Web Docs（HTTP）  
  https://developer.mozilla.org/ja/docs/Web/HTTP