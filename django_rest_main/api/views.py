from django.shortcuts import render,get_object_or_404
#from django.http import JsonResponse, HttpResponse
from students.models import Student
from employees.models import Employee
from .serializers import StudentSerializer,EmployeeSerializer
from rest_framework.response import Response
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.views import APIView
from rest_framework import mixins,generics,viewsets
from blogs.models import Blog,Comments
from blogs.serializrrs import BlogSerializer,CommentsSerializer
from .paginations import CustomPagination
from employees.filter import EmployeeFilter
from rest_framework.throttling import ScopedRateThrottle
from rest_framework.filters import SearchFilter,OrderingFilter
# Create your views here.
#function based
@api_view(['GET','POST'])
def studentview(request):
    if request.method == 'GET':
        #get all the data from the student table
        st=Student.objects.all()
        ser=StudentSerializer(st, many=True)
        return Response(ser.data,status=status.HTTP_200_OK)
    elif request.method=='POST':
        ser=StudentSerializer(data=request.data)
        if ser.is_valid():
            ser.save()
            return Response (ser.data,status=status.HTTP_201_CREATED)
        print(ser.errors)
        return Response (ser.errors,status=status. HTTP_400_BAD_REQUEST)  
@api_view(['GET','PUT','DELETE'])
def studpk(request,pk):
    try:
        st=Student.objects.get(pk=pk)
    except Student.DoesNotExist:
        return Response(status=status.HTTP_400_BAD_REQUEST)
    if request.method == 'GET':
        str=StudentSerializer(st)
        return Response(str.data,status=status.HTTP_200_OK)
    elif request.method =='PUT':
        
        str=StudentSerializer(st,data=request.data)
        if str.is_valid():
            str.save()
            return Response(str.data,status=status.HTTP_200_OK)
        else:
            return Response(str.errors,status=status.HTTP_400_BAD_REQUEST)
    elif request.method == 'DELETE':
        st.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
#class based
class employee(APIView):
    
   
    def get(self, request):
        em=Employee.objects.all()
        sr=EmployeeSerializer(em,many=True)
       
        return Response(sr.data) 
    def post(self,request):
        em=Employee.objects.all()  
        sr=EmployeeSerializer(data=request.data)
        if sr.is_valid():
            sr.save()
            return Response(sr.data,status=status.HTTP_201_CREATED)
        return Response(sr.errors,status=status.HTTP_400_BAD_REQUEST)
class employeedetail(APIView):
    def getobject(self,pk):
        try:

             return Employee.objects.get(pk=pk)

        except Employee.DoesNotExist:
            return Response(status=status.HTTP_400_BAD_REQUEST)
    def get(self,request,pk):

        sr=self.getobject(pk)
        t=EmployeeSerializer(sr)
        return Response(t.data,status=status.HTTP_201_CREATED)
    def put(self,request,pk):
        sr=self.getobject(pk)
        t=EmployeeSerializer(sr)
        if t.is_valid():
            t.save()
            return Response(t)
    def delete(self,request,pk):
        sr=self.getobject(pk)
        sr.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
#mixin
class emp(mixins.ListModelMixin,mixins.CreateModelMixin,generics.GenericAPIView):
    queryset=Employee.objects.all()
    serializer_class=EmployeeSerializer
    pagination_class=CustomPagination
    
    def get(self,request):
        return self.list(request)
    def post(self,request):
        return self.create(request)
    
class emppk(mixins.RetrieveModelMixin,mixins.UpdateModelMixin,mixins.DestroyModelMixin,generics.GenericAPIView):
    queryset=Employee.objects.all()
    serializer_class=EmployeeSerializer 
    
    def get(self,request,pk):
        return self.retrieve(request,pk)
    
    def put(self,request,pk):
        return self.update(request,pk)
    
    def delete(self,request,pk):
        return self.destroy(request,pk)

#generic
class Gemployee(generics.ListCreateAPIView):
    queryset=Employee.objects.all()
    serializer_class=EmployeeSerializer

class Gemployeedetail(generics.RetrieveUpdateDestroyAPIView):
    queryset=Employee.objects.all()
    serializer_class=EmployeeSerializer
    lookup_field = 'pk'
#viewsets.ModelViewSet  ellavu work aguthe this is enough
class vmemplo(viewsets.ModelViewSet):
    queryset=Employee.objects.all()
    serializer_class=EmployeeSerializer
    pagination_class=CustomPagination
    filterset_class=EmployeeFilter

    throttle_classes=[ScopedRateThrottle]
    throttle_scope='employe'
    
#blogs(nested serializer)
class blogsview(generics.ListCreateAPIView):
    queryset=Blog.objects.all()
    serializer_class=BlogSerializer
    filter_backends=[SearchFilter,OrderingFilter]
    search_fields=['blog_title']
    ordering_fields=['id']

class commentview(generics.ListCreateAPIView):
    queryset=Comments.objects.all()
    serializer_class=CommentsSerializer 
class blogdetail(generics.RetrieveUpdateDestroyAPIView):
    queryset=Comments.objects.all()
    serializer_class=CommentsSerializer 
    lookup_field='pk'
class comentdetail(generics.RetrieveUpdateDestroyAPIView):
    queryset=Comments.objects.all()
    serializer_class=CommentsSerializer 
    lookup_field='pk'

class employeeviewset(viewsets.ViewSet):
    def list(self,request):
        queryset=Employee.objects.all()
        serializer=EmployeeSerializer(queryset,many=True)
        return Response(serializer.data,status=status.HTTP_200_OK)
    def create(self,request):
        serializer=EmployeeSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response (serializer.data,status=status.HTTP_201_CREATED)
        print(serializer.errors)



   
    def retrieve(self,request,pk=None):
        sr=get_object_or_404(Employee,pk=pk)
        serializer=EmployeeSerializer(sr)
        return Response(serializer.data,status=status.HTTP_200_OK)
    def update(self,request,pk=None):
        sr=get_object_or_404(Employee,pk=pk)
        serializer=EmployeeSerializer(sr,data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
    def delete(self,request,pk=None):
        sr=get_object_or_404(Employee,pk=pk)
        sr.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

        

        