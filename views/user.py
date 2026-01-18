from flask import request, url_for, render_template, redirect, flash, Flask, session, jsonify
from flask.views import MethodView
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import select
from werkzeug.datastructures import MultiDict

from forms.build import WeaponBuildForm
from forms.user import SignUpForm, DeleteForm, UpdateForm
from models.models import User, Gun, Mod, Build, Tag

import hashlib


def hash(input_string: str, algorithm: str = 'sha256') -> str:
    hasher = hashlib.new(algorithm)

    hasher.update(input_string.encode('utf-8'))

    return hasher.hexdigest()


class UserList(MethodView):
    init_every_request = False

    def __init__(self, engine: SQLAlchemy):
        self.engine = engine

    def get(self):
        query = select(User)  # new version of using (sqlalchemy 2)
        users: list[User] = self.engine.session.execute(query).scalars()
        return render_template('user/list.html', users=users)


class UserView(MethodView):
    init_every_request = False

    def __init__(self, engine: SQLAlchemy):
        self.engine = engine

    def get(self, uid: str):
        query = User.query.where(User.id == uid)  # old style of sqlalchemy
        user: list[User] = self.engine.session.execute(query).scalar()
        if not user:
            return redirect(url_for('user.signup'))
        return render_template('user/read.html', user=user)


class UserUpdate(MethodView):
    init_every_request = False

    def __init__(self, engine: SQLAlchemy):
        self.engine = engine

    def get(self, uid: str):
        query = User.query.where(User.id == uid)
        user: User = self.engine.session.execute(query).scalar()
        if not user:
            return redirect(url_for('user.login'))
        form = UpdateForm(
            username=user.username,
            password=user.password,
        )
        return render_template('user/update.html', user=user, form=form)

    def post(self, uid: str):
        query = User.query.where(User.id == uid)
        user: User = self.engine.session.execute(query).scalar()
        if not user:
            return redirect(url_for('user.login'))

        form = SignUpForm(request.form)
        if form.validate():
            user.username = form.username.data
            user.password = hash(form.password.data)
            self.engine.session.commit()

        return redirect(url_for('user.view', uid=user.id))


class UserLogin(MethodView):
    init_every_request = False

    def __init__(self, engine: SQLAlchemy):
        self.engine = engine

    def get(self):
        form = SignUpForm()
        return render_template('user/login.html', form=form)

    def post(self):
        form = SignUpForm(request.form)
        if form.validate():
            query = User.query.where(User.username == form.username.data and User.password == hash(form.password.data))
            user: User = self.engine.session.execute(query).scalar()
            if not user:
                return redirect(url_for('user.login'))
            session['uid'] = user.id
            self.engine.session.commit()
            flash("you are in the system!", category='success')
        else:
            flash("trouble with username or password", category='error')

        return redirect(url_for('user.list'))


class UserSignUp(MethodView):
    init_every_request = False

    def __init__(self, engine: SQLAlchemy):
        self.engine = engine

    def get(self):
        form = SignUpForm()
        return render_template('user/signup.html', form=form)

    def post(self):
        form = SignUpForm(request.form)
        if form.validate():
            user = User(
                username=form.username.data,
                password=hash(form.password.data)
            )
            self.engine.session.add(user)
            self.engine.session.commit()
            flash("you are in the system!", category='success')
        else:
            flash("trouble with username or password", category='error')

        return redirect(url_for('user.list'))


class UserDelete(MethodView):
    init_every_request = False

    def __init__(self, engine: SQLAlchemy):
        self.engine = engine

    def get(self, uid):
        query = User.query.where(User.id == uid)
        user: User = self.engine.session.execute(query).scalar()
        if not user:
            return redirect(url_for('user.login'))
        form = DeleteForm()
        return render_template('user/delete.html', user=user, form=form)

    def post(self, uid: str):
        query = User.query.where(User.id == uid)
        user: User = self.engine.session.execute(query).scalar()
        if not user:
            return redirect(url_for('user.login'))
        form = DeleteForm(request.form)
        if form.validate():
            self.engine.session.delete(user)
            self.engine.session.commit()

        return redirect(url_for('user.list', user=user))


class Gunsmith(MethodView):
    init_every_request = False

    def __init__(self, engine: SQLAlchemy):
        self.engine = engine

    @staticmethod
    def prepare_form_data(raw_data):
        data = MultiDict()

        data['name'] = raw_data.get('name')
        data['base'] = raw_data.get('base')
        data['image'] = raw_data.get('image')

        parts = raw_data.get('parts', {})
        data['parts-muzzle_device'] = parts.get('дульный тормоз', '')
        data['parts-pistol_grip'] = parts.get('пистолетная рукоять', '')
        data['parts-stock'] = parts.get('приклад', '')
        data['parts-sights'] = parts.get('прицелы', '')
        data['parts-handguard'] = parts.get('цевьё', '')

        stats = raw_data.get('stats', {})
        data['stats-ergo'] = stats.get('ergo', '')
        data['stats-recoil'] = stats.get('recoil', '')
        data['stats-accuracy'] = stats.get('accuracy', '')

        return data

    def get(self, uid):

        query = User.query.where(User.id == uid)
        user: User = self.engine.session.execute(query).scalar()
        if not user:
            return redirect(url_for('user.login'))

        query = select(Gun)
        weapons: list[Gun] = self.engine.session.execute(query).scalars()
        weapons_dict = {gun.name: gun.image for gun in weapons}

        query = select(Mod)  # new version of using (sqlalchemy 2)
        mods: list[Mod] = self.engine.session.execute(query).scalars()

        sights, handguards, stocks, grips, muzzles = [], [], [], [], []

        for mod in mods:
            print(mod.name)
            match mod.type:
                case "Sight":
                    sights.append(mod.name)
                case "Handguard":
                    handguards.append(mod.name)
                case "Stock":
                    stocks.append(mod.name)
                case "Grip":
                    grips.append(mod.name)
                case "Muzzle":
                    muzzles.append(mod.name)

        mods_dict = {gun: {"Прицелы": sights,
                           "Цевьё": handguards,
                           "Приклад": stocks,
                           "Пистолетная рукоять": grips,
                           "Дульный тормоз": muzzles} for gun in weapons_dict}

        return render_template('user/gunsmith.html', weapons=weapons_dict, mods=mods_dict, user=user)

    def post(self, uid):

        raw_data = request.get_json()

        form_data = self.prepare_form_data(raw_data)
        form = WeaponBuildForm(form_data)

        query = select(Gun).where(Gun.name == form.base.data)
        gun: Gun = self.engine.session.execute(query).scalars().all()

        query = select(Build).where(Build.build_name == form.name.data)
        build_check: Build = self.engine.session.execute(query).scalars()

        tags: list[Tag] = []

        for tag in raw_data.get('tags'):
            query = select(Tag).where(Tag.name == tag)
            tags.append(self.engine.session.execute(query).scalars().all()[0])

        if form.validate():
            if not build_check:

                self.engine.session.query(Build).filter(Build.build_name == form.name.data).delete()
                self.engine.session.commit()

            build = Build(
                user_id=uid,
                gun_id=gun[0].id,
                build_name=form.name.data,
                base=form.base.data,
                muzzle=form.parts.muzzle_device.data,
                grip=form.parts.pistol_grip.data,
                stock=form.parts.stock.data,
                sight=form.parts.sights.data,
                handguard=form.parts.handguard.data,
                ergo=form.stats.ergo.data,
                recoil=form.stats.recoil.data,
                accuracy=form.stats.accuracy.data,
                tags=tags,
            )
            self.engine.session.add(build)
            self.engine.session.commit()
            return jsonify({'success': True})
        else:
            return jsonify({'success': False, 'errors': form.errors}), 400


class builds_page(MethodView):
    def __init__(self, engine: SQLAlchemy):
        self.engine = engine

    def get(self):
        query = select(Build)
        builds = self.engine.session.execute(query).scalars()
        return render_template('user/builds.html', builds=builds)


def add_user(app: Flask, engine: SQLAlchemy):
    # example of multi rule
    common_func = UserLogin.as_view('user.login', engine=engine)
    app.add_url_rule('/', view_func=common_func)
    app.add_url_rule('/user', view_func=common_func)
    app.add_url_rule('/login', view_func=common_func)
    app.add_url_rule('/user/builds', view_func=builds_page.as_view('user.builds_page', engine=engine))
    app.add_url_rule('/user/<uid>/gunsmith', view_func=Gunsmith.as_view('user.gunsmith', engine=engine))
    app.add_url_rule('/user/signup', view_func=UserSignUp.as_view('user.signup', engine=engine))
    app.add_url_rule('/user/list', view_func=UserList.as_view('user.list', engine=engine))
    app.add_url_rule('/user/<uid>', view_func=UserView.as_view('user.view', engine=engine))
    app.add_url_rule('/user/<uid>/update', view_func=UserUpdate.as_view('user.update', engine=engine))
    app.add_url_rule('/user/<uid>/delete', view_func=UserDelete.as_view('user.delete', engine=engine))
