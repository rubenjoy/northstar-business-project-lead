import angular from 'angular';
import { ProjectService } from './services/project.service';
import { ProjectListComponent } from './components/project-list.component';

const app = angular.module('gleniganApp', []);

app.service('ProjectService', ProjectService);
app.component('projectList', ProjectListComponent);

export default app;
